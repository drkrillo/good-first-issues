import csv
import requests
import pytest
from unittest.mock import patch, MagicMock, call

from app.core.api_handler import (
    APIClient,
    RepoManager,
    IssueManager,
    Utils,
    TemplateManager,
)
from app.core.custom_exceptions import APIError


class TestRepoManager:
        
    @patch('app.core.api_handler.APIClient')
    def test_extract_number_of_repos(self, mock_api_client):
        mock_api_instance = MagicMock()
        mock_api_client.return_value = mock_api_instance
        mock_api_instance.make_request.return_value = {'public_repos': 42}

        result = RepoManager().extract_number_of_repos('test_user', mock_api_instance)

        assert result == 42

    @patch('app.core.api_handler.APIClient')
    @patch('app.core.api_handler.RepoManager.extract_number_of_repos')
    def test_extract_repos(self, mock_extract_number, mock_api_client):
        mock_api_instance = MagicMock()
        mock_api_client.return_value = mock_api_instance
        
        # Mock 150 repos which should result in 2 pages
        mock_extract_number.return_value = 150
        
        # Mock the response for each page
        mock_api_instance.make_request.side_effect = [
            [{"url": "https://api.github.com/repos/owner/repo1", "language": "Python"},
             {"url": "https://api.github.com/repos/owner/repo2", "language": "JavaScript"}],
            [{"url": "https://api.github.com/repos/owner/repo3", "language": None}]
        ]

        result = RepoManager().extract_repos('test_user', mock_api_instance)

        assert len(result) == 3
        assert result == {
            "https://api.github.com/repos/owner/repo1": "Python",
            "https://api.github.com/repos/owner/repo2": "JavaScript",
            "https://api.github.com/repos/owner/repo3": "Other",
        }
        
        # Verify API calls
        assert mock_api_instance.make_request.call_count == 2
        mock_api_instance.make_request.assert_any_call(
            "https://api.github.com/users/test_user/repos?page=1&per_page=100",
            mock_api_instance
        )
        mock_api_instance.make_request.assert_any_call(
            "https://api.github.com/users/test_user/repos?page=2&per_page=100",
            mock_api_instance
        )

    @patch('app.core.api_handler.APIClient')
    def test_extract_number_of_repos_error(self, mock_api_client):
        mock_api_instance = MagicMock()
        mock_api_client.return_value = mock_api_instance
        mock_api_instance.make_request.return_value = {}  # Missing 'public_repos' key

        with pytest.raises(KeyError):
            RepoManager().extract_number_of_repos('test_user', mock_api_instance)

    @patch('app.core.api_handler.APIClient')
    @patch('app.core.api_handler.RepoManager.extract_number_of_repos')
    def test_extract_repos_error(self, mock_extract_number, mock_api_client):
        mock_api_instance = MagicMock()
        mock_api_client.return_value = mock_api_instance
        mock_extract_number.return_value = 1
        mock_api_instance.make_request.return_value = None  # Will cause TypeError

        with pytest.raises(TypeError):
            RepoManager().extract_repos('test_user', mock_api_instance)

class TestIssueManager:
    @patch('app.core.api_handler.APIClient')
    def test_extract_issue_data(self, mock_api_client):
        raw_issue = (
            "Python",
            {
                "repository_url": "https://api.github.com/repos/owner/repo",
                "title": "Test Issue",
                "html_url": "https://github.com/owner/repo/issues/1",
                "comments": 5,
                "labels": [
                    {"name": "good first issue"},
                    {"name": "bug"},
                    {"name": "help wanted"},
                ],
                "state": "open",
                "created_at": "2026-05-20T12:34:56Z",
                "updated_at": "2026-07-29T08:00:00Z",
            }
        )

        result = IssueManager().extract_issue_data(raw_issue)

        assert result == {
            "repo": "owner/repo",
            "language": "Python",
            "title": "Test Issue",
            "url": "https://github.com/owner/repo/issues/1",
            "comments": 5,
            "labels": ["bug", "help wanted"],
            "created_at": "2026-05-20",
            "updated_at": "2026-07-29",
        }
    @patch('app.core.api_handler.APIClient')
    def test_extract_issues_by_user_filters_unassigned(
        self,mock_api_client
    ):
        mock_api_instance = MagicMock()
        mock_api_client.return_value = mock_api_instance

        mock_api_instance.make_request.return_value = {
            "items": [
                {
                    "title": "Available issue",
                    "html_url": "https://github.com/owner/repo/issues/1",
                    "repository_url": "https://api.github.com/repos/owner/repo",
                    "comments": 0,
                }
            ]
        }

        result = IssueManager().extract_issues_by_user(
            "test_user",
            mock_api_instance
        )

        assert len(result) == 1

        request_url = mock_api_instance.make_request.call_args[0][0]

        assert "no:assignee" in request_url
        
    @patch('app.core.api_handler.APIClient')
    def test_extract_issue_data_drops_label_case_insensitively(self, mock_api_client):
        raw_issue = (
            "Python",
            {
                "repository_url": "https://api.github.com/repos/owner/repo",
                "title": "Test Issue",
                "html_url": "https://github.com/owner/repo/issues/1",
                "comments": 5,
                "labels": [
                    {"name": "Good First Issue"},
                    {"name": "bug"},
                ],
                "state": "open",
                "created_at": "2026-05-20T12:34:56Z",
                "updated_at": "2026-07-29T08:00:00Z",
            }
        )

        result = IssueManager().extract_issue_data(raw_issue)

        assert result["labels"] == ["bug"]

    @patch('app.core.api_handler.APIClient')
    def test_extract_issues_by_user(self, mock_api_client):
        mock_api_instance = MagicMock()
        mock_api_client.return_value = mock_api_instance

        mock_api_instance.make_request.return_value = {
            "items": [
                {
                    "title": "Test Issue",
                    "html_url": "https://github.com/owner/repo/issues/1",
                    "repository_url": "https://api.github.com/repos/owner/repo",
                    "comments": 5,
                }
            ]
        }

        result = IssueManager().extract_issues_by_user("test_user", mock_api_instance)

        assert len(result) == 1
        assert result[0]["title"] == "Test Issue"
        mock_api_instance.make_request.assert_called_once()

    @pytest.mark.parametrize("total_count", [150, 1000, 1001])
    @patch('app.core.api_handler.APIClient.make_request')
    def test_extract_issues_by_user_paginates(
        self, mock_request, mock_session, caplog, total_count
    ):
        expected_issues = [{"id": issue_id} for issue_id in range(min(total_count, 1000))]
        pages = [expected_issues[start:start + 100] for start in range(0, len(expected_issues), 100)]
        mock_request.side_effect = [
            {"total_count": total_count, "items": page} for page in pages
        ]

        result = IssueManager.extract_issues_by_user("test_user", mock_session, labels="help wanted")

        assert result == expected_issues
        search_url = (
            'https://api.github.com/search/issues?q=user:test_user+label:"help wanted"'
            '+state:open+is:issue+no:assignee&per_page=100'
        )
        assert mock_request.call_args_list == [
            call(f"{search_url}&page={page}", mock_session)
            for page in range(1, len(pages) + 1)
        ]
        warnings = [record.message for record in caplog.records if record.levelname == "WARNING"]
        if total_count > 1000:
            assert warnings == [
                "test_user: Search reported 1001 issues, but GitHub limits each search to 1000 results"
            ]
        else:
            assert warnings == []

    @patch('app.core.api_handler.APIClient.make_request')
    def test_extract_issues_by_user_invalid_later_page(self, mock_request, mock_session, caplog):
        first_page = [{"id": issue_id} for issue_id in range(100)]
        mock_request.side_effect = [{"total_count": 250, "items": first_page}, None]

        result = IssueManager.extract_issues_by_user("test_user", mock_session)

        assert result == first_page
        assert mock_request.call_count == 2
        assert "test_user: Invalid response from GitHub API for issue search page 2" in caplog.messages

    @patch('app.core.api_handler.APIClient')
    def test_extract_issues_by_user_error(self, mock_api_client):
        mock_api_instance = MagicMock()
        mock_api_client.return_value = mock_api_instance
        # Return a non-dict so .get() raises AttributeError
        mock_api_instance.make_request.return_value = None

        result = IssueManager().extract_issues_by_user("test_user", mock_api_instance)

        # The except block catches the error and returns empty list
        assert result == []

    @patch('app.core.api_handler.APIClient')
    def test_extract_issue_data_error(self, mock_api_client):
        raw_issue = (
            "Python",
            {
                # Missing required keys
                "repository_url": "https://api.github.com/repos/owner/repo"
            }
        )
        
        with pytest.raises(Exception):
            IssueManager().extract_issue_data(raw_issue)

class TestUtils:

    def test_utils_divide_and_round_up(self):
        result = Utils().divide_and_round_up(150, 100)
        assert result == 2

    def test_utils_create_list_from_lists(self):
        nested_list = [[1, 2, 3], [4, 5, 6], None, [7, 8]]
        result = Utils().create_list_from_lists(nested_list)
        assert result == [1, 2, 3, 4, 5, 6, 7, 8]

class TestAPIClient:

    @staticmethod
    def make_response(status, headers=None, text='{"message": "OK"}'):
        response = requests.Response()
        response.status_code = status
        response.url = "https://api.github.com/search/issues"
        response.headers.update(headers or {})
        response._content = text.encode("utf-8")
        return response

    def test_apiclient_make_request_success(self, mock_session): 
        url = "http://testurl.com"
        mock_response = mock_session.get.return_value
        mock_response.raise_for_status.return_value = None
        mock_response.json.return_value = {"message": "success"}

        # Llamar al método a probar
        result = APIClient.make_request(url, mock_session)
        
        # Validar el resultado
        assert result == {"message": "success"}
        mock_session.get.assert_called_once_with(url)

    def test_apiclient_make_request_error(self, mock_session): 
        url = "http://testurl.com"
        mock_response = mock_session.get.return_value
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError
        mock_response.text = 'Not Found'
        
        with pytest.raises(APIError) as excinfo:
            APIClient.make_request(url, mock_session)
                        
        assert excinfo.value.status_code == 404
        assert excinfo.value.message == 'Not Found'

    def test_apiclient_make_request_general_error(self, mock_session):
        url = "http://testurl.com"
        mock_session.get.side_effect = Exception("General error")
        
        with pytest.raises(Exception) as excinfo:
            APIClient.make_request(url, mock_session)
            
        assert str(excinfo.value) == "General error"

    def test_request_http_error_without_response_is_preserved(self, mock_session):
        request_error = requests.exceptions.HTTPError("Response unavailable")
        mock_session.get.side_effect = request_error

        with pytest.raises(requests.exceptions.HTTPError) as error:
            APIClient.make_request("https://api.github.com/search/issues", mock_session)

        assert error.value is request_error

    @pytest.mark.parametrize(
        "status, headers, text, expected_delay",
        [
            (403, {"retry-after": "5", "x-ratelimit-remaining": "0",
                   "x-ratelimit-reset": "1100"}, "Forbidden", 5),
            (403, {"x-ratelimit-remaining": "0", "x-ratelimit-reset": "1030"},
             "Forbidden", 31),
            (403, {"x-ratelimit-remaining": "0", "x-ratelimit-reset": "999"},
             "Forbidden", 1),
            (403, {}, "You have exceeded a secondary RATE LIMIT", 60),
            (429, {}, "Too Many Requests", 60),
            (429, {"Retry-After": "0"}, "Too Many Requests", 0),
            (429, {"Retry-After": "-2"}, "Too Many Requests", 60),
            (429, {"Retry-After": "invalid", "x-ratelimit-remaining": "0",
                   "x-ratelimit-reset": "1030"}, "Too Many Requests", 31),
            (403, {"x-ratelimit-remaining": "0", "x-ratelimit-reset": "invalid"},
             "Forbidden", 60),
            (403, {"x-ratelimit-remaining": "0"}, "Forbidden", 60),
        ],
    )
    def test_retries_rate_limited_requests(
        self, mock_session, mocker, status, headers, text, expected_delay
    ):
        sleep = mocker.patch("app.core.api_handler.time.sleep")
        mocker.patch("app.core.api_handler.time.time", return_value=1000)
        mock_session.get.side_effect = [
            self.make_response(status, headers, text), self.make_response(200)
        ]
        url = "https://api.github.com/search/issues"

        assert APIClient.make_request(url, mock_session) == {"message": "OK"}

        sleep.assert_called_once_with(expected_delay)
        assert mock_session.get.call_args_list == [call(url), call(url)]

    def test_rate_limit_retries_back_off_and_raise_final_error(self, mock_session, mocker):
        sleep = mocker.patch("app.core.api_handler.time.sleep")
        mock_session.get.side_effect = [
            self.make_response(429),
            self.make_response(429),
            self.make_response(429),
            self.make_response(429, text="Still rate limited"),
        ]

        with pytest.raises(APIError) as error:
            APIClient.make_request("https://api.github.com/search/issues", mock_session)

        assert error.value.status_code == 429
        assert error.value.message == "Still rate limited"
        assert mock_session.get.call_count == 4
        assert sleep.call_args_list == [call(60), call(120), call(240)]

    def test_repeated_retry_after_values_still_back_off(self, mock_session, mocker):
        sleep = mocker.patch("app.core.api_handler.time.sleep")
        mock_session.get.side_effect = [
            self.make_response(429, {"Retry-After": "5"}),
            self.make_response(429, {"Retry-After": "3"}),
            self.make_response(429, {"Retry-After": "25"}),
            self.make_response(200),
        ]

        assert APIClient.make_request(
            "https://api.github.com/search/issues", mock_session
        ) == {"message": "OK"}
        assert sleep.call_args_list == [call(5), call(10), call(25)]

    @pytest.mark.parametrize("status", [401, 403, 404, 500])
    def test_non_rate_limit_errors_fail_immediately(self, mock_session, mocker, status):
        sleep = mocker.patch("app.core.api_handler.time.sleep")
        mock_session.get.return_value = self.make_response(
            status, {"X-RateLimit-Remaining": "42", "X-RateLimit-Reset": "1100"},
            "Request failed",
        )

        with pytest.raises(APIError) as error:
            APIClient.make_request("https://api.github.com/search/issues", mock_session)

        assert error.value.status_code == status
        assert mock_session.get.call_count == 1
        sleep.assert_not_called()

class TestAPIError:
    def test_api_error_str(self):
        error = APIError(404, "Not Found")
        assert str(error) == "APIError 404: Not Found"

class TestTemplateManager:
    def test_format_response(self):
        issues = [
            {
                'language': 'Python',
                'title': 'Issue 1',
                'url': 'url1',
                'comments': 5,
                'repo': 'repo1'
            },
            {
                'language': 'Python',
                'title': 'Issue 2',
                'url': 'url2',
                'comments': 2,
                'repo': 'repo2'
            },
            {
                'language': 'JavaScript',
                'title': 'Issue 3',
                'url': 'url3',
                'comments': 3,
                'repo': 'repo3'
            }
        ]

        result = TemplateManager().format_response(issues)

        # Returns a flat list sorted by language, then by comments
        assert len(result) == 3

        # JavaScript comes first alphabetically
        assert result[0]['language'] == 'JavaScript'
        assert result[0]['title'] == 'Issue 3'

        # Python issues sorted by comments (ascending)
        assert result[1]['language'] == 'Python'
        assert result[1]['comments'] == 2
        assert result[2]['language'] == 'Python'
        assert result[2]['comments'] == 5

    def test_render_template(self, tmp_path):
        # Create a temporary template file
        template_dir = tmp_path / "templates"
        template_dir.mkdir()
        template_file = template_dir / "README.md.j2"
        template_content = """# Good First Issues ({{ today }})

{% for result in results -%}
| {{ result.repo }} | {{ result.language }} | [{{ result.title }}]({{ result.url }}) | {{ result.comments }} |
{% endfor %}"""
        template_file.write_text(template_content)

        # Create a temporary CSV file
        csv_file = tmp_path / "issues.csv"
        csv_file.write_text(
            "repo,language,title,url,comments,created_at,updated_at\n"
            "owner/repo,Python,Test Issue,https://example.com,5,2024-01-01,2024-01-02\n"
        )

        today = "2024-03-01"

        # Only mock the write to README.md
        def mock_open_wrapper(original_open):
            def wrapped_open(*args, **kwargs):
                if args[0] == "README.md":
                    mock_file = MagicMock()
                    mock_file.write = MagicMock()
                    return mock_file
                return original_open(*args, **kwargs)
            return wrapped_open

        with patch('builtins.open', side_effect=mock_open_wrapper(open)) as mock_open:
            rendered = TemplateManager().render_template(
                str(csv_file), str(template_dir), today
            )

            assert "Good First Issues (2024-03-01)" in rendered
            assert "owner/repo" in rendered
            assert "Python" in rendered
            assert "Test Issue" in rendered

            # Verify the write to README.md
            write_calls = [call for call in mock_open.call_args_list if call[0][0] == "README.md"]
            assert len(write_calls) == 1
            assert write_calls[0][0][1] == "w+"

    def test_write_output_csv(self, tmp_path):
        issues = [
            {
                'repo': 'owner/repo',
                'language': 'Python',
                'title': 'Issue 1',
                'url': 'https://example.com',
                'comments': 5,
                'labels': ['bug'],
                'created_at': '2024-01-01',
                'updated_at': '2024-01-02',
            }
        ]
        output_file = str(tmp_path / "output.csv")

        TemplateManager.write_output(issues, output_file)

        with open(output_file) as f:
            content = f.read()
        assert "owner/repo" in content
        assert "Python" in content

    def test_write_output_csv_renders_labels_as_readable_text(self, tmp_path):
        issues = [
            {
                'repo': 'owner/repo',
                'language': 'Python',
                'title': 'Issue 1',
                'url': 'https://example.com',
                'comments': 5,
                'labels': ['bug', 'help wanted'],
                'created_at': '2024-01-01',
                'updated_at': '2024-01-02',
            }
        ]
        output_file = str(tmp_path / "output.csv")

        TemplateManager.write_output(issues, output_file)

        with open(output_file, newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))

        assert rows[0]['labels'] == 'bug; help wanted'
        assert '[' not in rows[0]['labels']

    def test_write_output_csv_with_no_labels(self, tmp_path):
        issues = [
            {
                'repo': 'owner/repo',
                'language': 'Python',
                'title': 'Issue 1',
                'url': 'https://example.com',
                'comments': 5,
                'labels': [],
                'created_at': '2024-01-01',
                'updated_at': '2024-01-02',
            }
        ]
        output_file = str(tmp_path / "output.csv")

        TemplateManager.write_output(issues, output_file)

        with open(output_file, newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))

        assert rows[0]['labels'] == ''

    def test_write_output_json(self, tmp_path):
        import json
        issues = [
            {
                'repo': 'owner/repo',
                'language': 'Python',
                'title': 'Issue 1',
                'url': 'https://example.com',
                'comments': 5,
            }
        ]
        output_file = str(tmp_path / "output.json")

        TemplateManager.write_output(issues, output_file)

        with open(output_file) as f:
            data = json.load(f)
        assert len(data) == 1
        assert data[0]['repo'] == 'owner/repo'

    def test_write_output_invalid_format(self, tmp_path):
        output_file = str(tmp_path / "output.txt")

        with pytest.raises(ValueError, match="Unsupported output format"):
            TemplateManager.write_output([], output_file)


class TestConfig:
    def test_get_template_path(self):
        from app.core.config import get_template_path
        result = get_template_path()
        assert "templates" in result

