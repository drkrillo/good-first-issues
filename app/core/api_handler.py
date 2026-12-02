import csv
import math 
import time
import requests
from jinja2 import Environment, FileSystemLoader

from app.core.custom_exceptions import APIError
import app.core.config

import logging
from collections import defaultdict


class RepoManager:
    @staticmethod
    def extract_number_of_repos(user, session):
        """
        Takes a username and aiohttp sesion and returns
        thetotal number of open repositories.
        """
        user_url = f"https://api.github.com/users/{user}"
        
        resp_json = APIClient().make_request(user_url, session)
        try:
            num_repos = resp_json['public_repos']
        except KeyError as error:
            logging.error(error)
            raise
        return num_repos

    @staticmethod
    def extract_repos(user, session, repos_per_page=100):
        """
        Takes a username, session and number of repos per page
        and returns a dictionary mapping repo URLs to their primary language.
        """
        repos_with_language = {}
        number_of_repos = RepoManager().extract_number_of_repos(user, session)
        number_of_pages = Utils().divide_and_round_up(number_of_repos)
        for page in range(1, number_of_pages + 1):
            user_url = f"https://api.github.com/users/{user}/repos?page={page}&per_page={repos_per_page}"
            resp_json = APIClient().make_request(user_url, session)
            try:
                for repo in resp_json:
                    lang = repo.get('language')
                    repos_with_language[repo['url']] = lang if lang else "Other"
            except TypeError as error:
                logging.error(error)
                raise

        return repos_with_language


class IssueManager:
    @staticmethod
    def extract_issue_data(raw_issue: tuple):
        """
        Takes an issue (language, issue dict)
        and returns a depurated dict withissue data.
        """
        issue = {}
        try:
            issue['repo'] = raw_issue[1]['repository_url'].split('repos/')[1]
            issue['language'] = raw_issue[0]
            issue['title'] = raw_issue[1]['title']
            issue['url'] = raw_issue[1]['html_url']
            issue['comments'] = raw_issue[1]['comments']
            issue['labels'] = [
                l['name'] for l in raw_issue[1].get('labels', [])
                if l['name'].lower() != 'good first issue'
            ]
            # Keep only the date part (YYYY-MM-DD) of the ISO 8601 timestamps.
            issue['created_at'] = raw_issue[1].get('created_at', '')[:10]
            issue['updated_at'] = raw_issue[1].get('updated_at', '')[:10]

            return issue
        except Exception as error:
            logging.error(error)
            raise


    @staticmethod
    def extract_issues_by_user(user, session, labels="good first issue"):
        """
        Uses GitHub Search API to find open issues with a specified label
        for a user or organization, up to GitHub's per-search result limit.
        """
        issues_per_page = 100
        max_results = 1000
        search_url = (
            f'https://api.github.com/search/issues?q=user:{user}+label:"{labels}"'
            f'+state:open+is:issue+no:assignee&per_page={issues_per_page}'
        )

        logging.info(f"Searching issues with URL: {search_url}")

        client = APIClient()
        resp_json = client.make_request(f"{search_url}&page=1", session)

        if not isinstance(resp_json, dict):
            logging.error("Invalid response received from GitHub API")
            return []

        items = list(resp_json.get('items', []))
        total_count = resp_json.get('total_count', 0)
        if total_count > max_results:
            logging.warning(
                "%s: Search reported %d issues, but GitHub limits each search to %d results",
                user, total_count, max_results,
            )

        number_of_pages = Utils.divide_and_round_up(
            min(total_count, max_results), issues_per_page
        )
        for page in range(2, number_of_pages + 1):
            resp_json = client.make_request(f"{search_url}&page={page}", session)
            if not isinstance(resp_json, dict):
                logging.error(
                    "%s: Invalid response from GitHub API for issue search page %d", user, page
                )
                break
            items.extend(resp_json.get('items', []))


        logging.info(f"{user}: Found {len(items)} issues out of {total_count} total")

        return items

        
class TemplateManager:
    @staticmethod
    def format_response(issues: list) -> list:
        """
        Takes a list of issues, and returns them sorted by language and comments.
        """
        unique_languages = sorted(set([issue['language'] for issue in issues]))
        formatted_results = []

        for language in unique_languages:
            results = [issue for issue in issues if issue['language'] == language]
            sorted_results = sorted(results, key=lambda x: x['comments'])
            formatted_results.append(sorted_results)

        sorted_formatted_results = Utils.create_list_from_lists(formatted_results)
        return sorted_formatted_results

    @staticmethod
    def render_template(csv_path, template_path, today):
        """
        Takes a template, csv_path and today date
        and returns the rendered template.
        """
        results = []

        with open(csv_path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            for row in reader:
                results.append({
                    'repo': row['repo'],
                    'language': row['language'],
                    'title': row['title'].replace('|', '\\|'), # Escape '|' to avoid breaking markdown table rows
                    'url': row['url'],
                    'comments': row['comments'],
                    'created_at': row.get('created_at', ''),
                    'updated_at': row.get('updated_at', ''),
                })

        env = Environment(loader=FileSystemLoader(template_path))

        template = env.get_template('README.md.j2')
        rendered_readme = template.render(results=results, today=today)

        with open("README.md", "w+", encoding="utf-8") as f:
            f.write(rendered_readme)

        return rendered_readme

    @staticmethod
    def write_output(issues, output_file):
        """
        Write issues to a file in CSV or JSON format.
        """
        import json

        ext = output_file.lower().split('.')[-1]

        if ext == 'csv':
            with open(output_file, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(
                    f,
                    fieldnames=[
                        'repo',
                        'language',
                        'title',
                        'url',
                        'comments',
                        'labels',
                        'created_at',
                        'updated_at',
                    ]
                )
                writer.writeheader()
                for issue in issues:
                    row = dict(issue)
                    if isinstance(row.get('labels'), list):
                        row['labels'] = '; '.join(row['labels'])
                    writer.writerow(row)

        elif ext == 'json':
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(issues, f, indent=2)

        else:
            raise ValueError(
                f"Unsupported output format: .{ext} "
                f"(use --output issues.csv or --output issues.json)"
            )
    
class Utils:
    @staticmethod
    def divide_and_round_up(num: int,  denom: int=100):
        """
        Takes two numbers and returns the first biggest int.
        """
        total = num / denom
        total_round_up = math.ceil(total)
        return total_round_up
    
    @staticmethod
    def create_list_from_lists(target: list):
        """
        Takes a list of lists and 
        returns a coninuous list with aall elements.
        """
        list_of_lists = []
        for element in target:
            if element != None:
                for e in element:
                    list_of_lists.append(e)
        return list_of_lists
    
class APIClient:
    MAX_RATE_LIMIT_RETRIES = 3

    @staticmethod
    def _rate_limit_delay(response):
        """Return the minimum retry delay, or None for other HTTP errors."""
        if response.status_code not in (403, 429):
            return None

        retry_after = response.headers.get("Retry-After")
        quota_exhausted = response.headers.get("X-RateLimit-Remaining") == "0"
        if (
            response.status_code == 403
            and retry_after is None
            and not quota_exhausted
            and "rate limit" not in response.text.lower()
        ):
            return None

        if retry_after is not None:
            try:
                delay = int(retry_after)
            except ValueError:
                pass
            else:
                if delay >= 0:
                    return delay

        if quota_exhausted:
            try:
                reset_at = int(response.headers.get("X-RateLimit-Reset", ""))
            except ValueError:
                pass
            else:
                # Allow for the runner's clock being slightly ahead of GitHub's.
                return max(reset_at - time.time(), 0) + 1

        return 60

    @staticmethod
    def make_request(url, session):
        previous_delay = 0
        for attempt in range(APIClient.MAX_RATE_LIMIT_RETRIES + 1):
            response = None
            try:
                response = session.get(url)
                response.raise_for_status()
                return response.json()
            except requests.exceptions.HTTPError as error:
                if error.response is not None:
                    response = error.response
                if response is None:
                    raise
                if attempt == APIClient.MAX_RATE_LIMIT_RETRIES:
                    raise APIError(response.status_code, response.text) from error

                delay = APIClient._rate_limit_delay(response)
                if delay is None:
                    raise APIError(response.status_code, response.text) from error
                if attempt:
                    delay = max(delay, 2 * max(previous_delay, 1))
                logging.warning("GitHub rate limit reached. Retrying in %g seconds", delay)
                time.sleep(delay)
                previous_delay = delay
            except Exception as error:
                logging.error(f'Another error occurred: {error}')
                raise
        
