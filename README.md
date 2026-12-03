<div align="center">

# Good First Issues

[![Update Issues](https://github.com/drkrillo/good-first-issues/actions/workflows/update-issues.yml/badge.svg)](https://github.com/drkrillo/good-first-issues/actions/workflows/update-issues.yml)
[![GitHub Marketplace](https://img.shields.io/badge/Marketplace-Good%20First%20Issues-green?logo=github)](https://github.com/marketplace/actions/good-first-issues)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

This repo helps you automatically discover open issues labeled **good first issue** across GitHub repositories. It is a **community driven project**, and always welcoming interested contributors. Updated daily via GitHub Actions.

</div>

---

## Overview

This tool scans public repositories for a given list of GitHub usernames or organizations, collects issues tagged with `good first issue`, and renders them into a browsable table. It is available both as a **standalone script** and as a **GitHub Action** on the Marketplace.

## Documentation

| Resource | Description |
|---|---|
| [Contributing](CONTRIBUTING.md) | Guidelines for contributing to this project. It's not that long. Read it! |
| [Action Usage Guide](docs/action-usage.md) | How to use this Action in your workflows |
| [Local Setup](docs/setup.md) | How to install, configure, and run the project locally |
| [How It Works](docs/how-it-works.md) | Architecture and internal logic |
| [MCP Server](docs/mcp-server.md) | Query the issues from an AI assistant |
| [Testing](TESTING.md) | How to run the test suite |

## Usage as a GitHub Action

Add the following step to any workflow file:

```yaml
- name: Fetch good first issues
  uses: drkrillo/good-first-issues@v2
  with:
    usernames: "owner1,owner2,owner3"
    github-token: ${{ secrets.GITHUB_TOKEN }}
    output-format: csv          # csv (default) or json
    output-path: issues.csv     # default: good_first_issues.csv
```

The action outputs a CSV or JSON file with all discovered issues.

| Input | Required | Default | Description |
|---|---|---|---|
| `github-token` | Yes | — | GitHub token for API access |
| `usernames` | No | `''` | Comma-separated GitHub usernames or organizations to scan |
| `output-format` | No | `csv` | Output format: `csv` or `json` |
| `output-path` | No | `good_first_issues.csv` | Path where the output file is written |

For complete workflow examples, output schema, and authentication details, see the [Action Usage Guide](docs/action-usage.md).

---

## ⭐ Support

Did the repo helped you finding an issue? learning something? Consider giving it a star :) Helps keeping me motivated!

---

## Good First Issues <sub><sub>Last run: 2026-12-03</sub></sub>

| Repo | Language | Title | Comments | Created | Updated |
|---|---|---|---|---|---|
| microsoft/Azure-Secure-Enclave-for-Research | Bicep | [Create private endpoint for the `dfs` endpoint of the storage account](https://github.com/microsoft/Azure-Secure-Enclave-for-Research/issues/4) | 0 | 2022-08-12 | 2022-08-12 |
| microsoft/jbpf | C | [jbpf_io_ipc_test passes with error messages](https://github.com/microsoft/jbpf/issues/54) | 0 | 2025-03-17 | 2025-03-27 |
| microsoft/ebpf-for-windows | C | [[low-pri] cmake project generation steps show warnings or non-critical errors](https://github.com/microsoft/ebpf-for-windows/issues/2944) | 0 | 2023-10-03 | 2024-02-29 |
| microsoft/SysinternalsEBPF | C | [Check installer permissions using geteuid](https://github.com/microsoft/SysinternalsEBPF/issues/43) | 0 | 2023-09-21 | 2024-01-10 |
| microsoft/ebpf-for-windows | C | [Add automatic test for the `ebpf_tracing.cmd`](https://github.com/microsoft/ebpf-for-windows/issues/2365) | 0 | 2023-04-22 | 2025-01-31 |
| microsoft/ntttcp | C | [Negative Average Latency Numbers](https://github.com/microsoft/ntttcp/issues/14) | 0 | 2022-12-08 | 2026-02-24 |
| microsoft/ebpf-for-windows | C | [Add additional macros for assert + action combinations](https://github.com/microsoft/ebpf-for-windows/issues/1584) | 0 | 2022-11-07 | 2022-11-14 |
| microsoft/ebpf-for-windows | C | [Create separate DebugSanitize and ReleaseSanitize build configurations](https://github.com/microsoft/ebpf-for-windows/issues/1150) | 0 | 2022-05-25 | 2022-06-06 |
| microsoft/ebpf-for-windows | C | [Convert-Bpf2Native.ps1 should add resource strings](https://github.com/microsoft/ebpf-for-windows/issues/1102) | 0 | 2022-05-14 | 2022-05-16 |
| microsoft/ebpf-for-windows | C | [Unify ebpf_execution_type_t and ebpf_code_type_t into one enum.](https://github.com/microsoft/ebpf-for-windows/issues/866) | 0 | 2022-04-01 | 2025-10-02 |
| microsoft/ebpf-for-windows | C | [When ebpfcore is not running, ebpf_program_load() returns EBPF_INVALID_FD](https://github.com/microsoft/ebpf-for-windows/issues/662) | 0 | 2021-11-17 | 2021-11-22 |
| microsoft/msquic | C | [Expand unit testing of Resumption Tickets](https://github.com/microsoft/msquic/issues/1219) | 0 | 2021-02-10 | 2025-01-30 |
| microsoft/msquic | C | [Desired Version Negotiation Extension tests](https://github.com/microsoft/msquic/issues/1218) | 0 | 2021-02-09 | 2025-10-30 |
| microsoft/msquic | C | [Support qlog Logging Format](https://github.com/microsoft/msquic/issues/1158) | 0 | 2021-01-14 | 2025-11-06 |
| microsoft/ntttcp | C | [per-thread throughput is always 0.00 with ntttcp version 5.40.](https://github.com/microsoft/ntttcp/issues/24) | 1 | 2025-03-14 | 2026-02-17 |
| microsoft/jbpf | C | [Remove JBPF_EXPERIMENTAL_FEATURES from  header files](https://github.com/microsoft/jbpf/issues/26) | 1 | 2024-12-13 | 2026-11-07 |
| microsoft/ntttcp | C | [Incorrect processing of the test pattern](https://github.com/microsoft/ntttcp/issues/23) | 1 | 2024-11-14 | 2026-02-17 |
| microsoft/ebpf-for-windows | C | [`install_ebpf.psm1` should not deploy to `$Env:systemroot\system32`](https://github.com/microsoft/ebpf-for-windows/issues/2945) | 1 | 2023-10-04 | 2023-10-09 |
| microsoft/ebpf-for-windows | C | [Missing `%(AdditionalIncludeDirectories)`](https://github.com/microsoft/ebpf-for-windows/issues/2320) | 1 | 2023-04-13 | 2026-08-24 |
| microsoft/ebpf-for-windows | C | [Use Mermaid for Architecture Diagrams](https://github.com/microsoft/ebpf-for-windows/issues/995) | 1 | 2022-04-22 | 2024-09-26 |
| microsoft/ebpf-for-windows | C | [Change  std::vector<map_cache_t> to std::map<uint64_t, map_cache_t>](https://github.com/microsoft/ebpf-for-windows/issues/211) | 1 | 2021-05-20 | 2025-01-28 |
| microsoft/cpp_client_telemetry | C | [IOfflineStorage bindings to support LevelDB](https://github.com/microsoft/cpp_client_telemetry/issues/432) | 1 | 2020-06-10 | 2020-06-13 |
| microsoft/msquic | C | [Support in-memory certificate stores](https://github.com/microsoft/msquic/issues/4951) | 2 | 2025-03-27 | 2026-05-26 |
| microsoft/ntttcp | C | [ERROR: WaitForWorkerThreads failed: WaitForMultipleObjects returned an unexpected value](https://github.com/microsoft/ntttcp/issues/2) | 2 | 2021-07-27 | 2026-02-25 |
| microsoft/ebpf-for-windows | C | [_ebpf_result_to_ntstatus should be exported from ebpf_platform](https://github.com/microsoft/ebpf-for-windows/issues/267) | 2 | 2021-06-10 | 2021-08-28 |
| microsoft/PowerToys | C | [[PT Run] [Time and Date plugin] Add friendly date/time format](https://github.com/microsoft/PowerToys/issues/16809) | 3 | 2022-03-05 | 2026-07-03 |
| microsoft/PowerToys | C | [.opus support for Peek](https://github.com/microsoft/PowerToys/issues/42576) | 4 | 2025-10-18 | 2026-06-28 |
| microsoft/msquic | C | [unable to recreate published binaries from published assets ](https://github.com/microsoft/msquic/issues/3395) | 4 | 2023-02-03 | 2026-01-14 |
| microsoft/msquic | C | [Support for multiple server certificates](https://github.com/microsoft/msquic/issues/3141) | 5 | 2022-10-12 | 2025-01-30 |
| microsoft/msquic | C | [Failing to use close-on-exec](https://github.com/microsoft/msquic/issues/4980) | 7 | 2025-04-08 | 2026-10-13 |
| microsoft/msquic | C | [Using custom CA with TLS certificates](https://github.com/microsoft/msquic/issues/2820) | 7 | 2022-06-14 | 2025-12-09 |
| microsoft/PowerToys | C | [Handle CA2227 appropriately](https://github.com/microsoft/PowerToys/issues/11646) | 12 | 2021-06-07 | 2026-09-30 |
| microsoft/profile-explorer | C# | [Mapping code gap?](https://github.com/microsoft/profile-explorer/issues/7) | 0 | 2025-02-10 | 2026-03-27 |
| microsoft/micronaire | C# | [Unit tests](https://github.com/microsoft/micronaire/issues/10) | 0 | 2024-10-04 | 2024-10-04 |
| microsoft/ga4gh-tes | C# | [Create factory method for TesTask creation](https://github.com/microsoft/ga4gh-tes/issues/396) | 0 | 2023-09-11 | 2025-02-14 |
| microsoft/ga4gh-tes | C# | [Rename Martha~ to something like DrsResolver](https://github.com/microsoft/ga4gh-tes/issues/392) | 0 | 2023-09-08 | 2025-03-06 |
| microsoft/VSSDK-Analyzers | C# | [Analyzer to encourage canceling work on shutdown](https://github.com/microsoft/VSSDK-Analyzers/issues/230) | 0 | 2023-08-10 | 2023-08-10 |
| microsoft/component-detection | C# | [Migrate away from Moq](https://github.com/microsoft/component-detection/issues/709) | 0 | 2023-08-09 | 2023-08-09 |
| microsoft/onefuzz | C# | [A CPU-bound tokio task can block oom-checking](https://github.com/microsoft/onefuzz/issues/3379) | 0 | 2023-08-02 | 2023-08-02 |
| microsoft/TinyBlazorAdmin | C# | [UPgrade to .NET 7.0](https://github.com/microsoft/TinyBlazorAdmin/issues/97) | 0 | 2022-12-25 | 2023-10-22 |
| microsoft/RecursiveExtractor | C# | [Improve tests to validate the correct contents of extracted files](https://github.com/microsoft/RecursiveExtractor/issues/104) | 0 | 2022-12-20 | 2022-12-20 |
| microsoft/Power-Fx | C# | [Move GetUniqueTexlRuntimeName off of TexlFunction](https://github.com/microsoft/Power-Fx/issues/693) | 0 | 2022-09-26 | 2022-09-26 |
| microsoft/ApplicationInspector | C# | [More Comprehensive Rules Verifier Self-Test Report](https://github.com/microsoft/ApplicationInspector/issues/507) | 0 | 2022-08-31 | 2022-11-16 |
| microsoft/AttackSurfaceAnalyzer | C# | [Improve Mac OS Certificate Parsing to import PEM directly](https://github.com/microsoft/AttackSurfaceAnalyzer/issues/660) | 0 | 2022-08-25 | 2022-11-17 |
| microsoft/MixedReality-GraphicsTools-Unity | C# | [Box projection for reflection probes](https://github.com/microsoft/MixedReality-GraphicsTools-Unity/issues/54) | 0 | 2022-07-06 | 2022-11-09 |
| microsoft/MixedReality-GraphicsTools-Unity | C# | [Add programmatic iridescence support](https://github.com/microsoft/MixedReality-GraphicsTools-Unity/issues/21) | 0 | 2022-06-14 | 2022-11-09 |
| microsoft/SPID-and-Digital-Identity-Enabler | C# | [Use CertStore to retrieve certificate instead of reading from FileSystem](https://github.com/microsoft/SPID-and-Digital-Identity-Enabler/issues/3) | 0 | 2022-04-15 | 2022-04-15 |
| microsoft/Power-Fx | C# | [Review FormulaValue.New for nullability consistency](https://github.com/microsoft/Power-Fx/issues/241) | 0 | 2022-03-22 | 2022-04-07 |
| microsoft/OSSGadget | C# | [Generate docs on build and publish to GitHub pages](https://github.com/microsoft/OSSGadget/issues/312) | 0 | 2022-03-15 | 2022-11-17 |
| microsoft/K2Bridge | C# | [Support meaningful error messages (Kibana)](https://github.com/microsoft/K2Bridge/issues/133) | 0 | 2022-01-19 | 2022-05-17 |
| microsoft/OSSGadget | C# | [Add Documentation Examples for what mutators generate](https://github.com/microsoft/OSSGadget/issues/284) | 0 | 2021-11-19 | 2022-11-17 |
| microsoft/FactoryOrchestrator | C# | [Provide more system metrics in System Information flyout](https://github.com/microsoft/FactoryOrchestrator/issues/183) | 0 | 2021-08-07 | 2021-08-07 |
| microsoft/OSSGadget | C# | [Consider moving crypto library detections to Application Inspector](https://github.com/microsoft/OSSGadget/issues/259) | 0 | 2021-07-23 | 2022-11-17 |
| microsoft/onefuzz | C# | [Enable assertions about integration test output blobs/containers](https://github.com/microsoft/onefuzz/issues/697) | 0 | 2021-03-18 | 2023-03-06 |
| microsoft/onefuzz | C# | [Do an early-checking the platform specific tools (`robocoby` or `rsync`) from here, and `cdb` or `gdb` for the crash reporting tasks during initialization.](https://github.com/microsoft/onefuzz/issues/669) | 0 | 2021-03-12 | 2023-03-06 |
| microsoft/qsharp-runtime | C# | [Auto-generated options in entry point driver should have a fallback description](https://github.com/microsoft/qsharp-runtime/issues/455) | 0 | 2020-12-01 | 2020-12-01 |
| microsoft/FactoryOrchestrator | C# | [Add support for a "Shutdown/Reboot Task"](https://github.com/microsoft/FactoryOrchestrator/issues/41) | 0 | 2020-10-14 | 2020-10-14 |
| microsoft/Forge | C# | [Add callback after LeafNode ActionResponse gets persisted](https://github.com/microsoft/Forge/issues/28) | 0 | 2020-08-20 | 2020-08-20 |
| microsoft/Forge | C# | [SubroutineInput - StartOverOnRetry flag](https://github.com/microsoft/Forge/issues/27) | 0 | 2020-08-20 | 2020-08-20 |
| microsoft/Forge | C# | [Make RetryExhaustedOnAction and TimeoutOnAction strings accessible from Tree](https://github.com/microsoft/Forge/issues/26) | 0 | 2020-08-20 | 2020-08-20 |
| microsoft/MixedReality-WebRTC | C# | [Do not use "Remove-Item -Recurse" in build/CI scripts](https://github.com/microsoft/MixedReality-WebRTC/issues/327) | 0 | 2020-05-07 | 2020-05-07 |
| microsoft/AuthJanitor | C# | [Unit/Build Tests](https://github.com/microsoft/AuthJanitor/issues/6) | 0 | 2020-04-28 | 2020-04-28 |
| microsoft/K2Bridge | C# | [Duplicate configuration setting](https://github.com/microsoft/K2Bridge/issues/34) | 0 | 2020-03-22 | 2022-05-17 |
| microsoft/K2Bridge | C# | [Convert Visitor partial class to async/await](https://github.com/microsoft/K2Bridge/issues/22) | 0 | 2020-03-03 | 2022-05-17 |
| microsoft/qsharp-compiler | C# | [VS Code extension attempts to launch Windows language server when remoted to Linux](https://github.com/microsoft/qsharp-compiler/issues/323) | 0 | 2020-02-21 | 2020-04-20 |
| microsoft/data-accelerator | C# | [Web: Enable uploading jar files and csv from the web portal](https://github.com/microsoft/data-accelerator/issues/27) | 0 | 2019-04-18 | 2019-04-18 |
| microsoft/data-accelerator | C# | [Web: Handle saving automatically and avoid navigating away with changes](https://github.com/microsoft/data-accelerator/issues/25) | 0 | 2019-04-18 | 2019-04-18 |
| microsoft/data-accelerator | C# | [Services: Improve comment support](https://github.com/microsoft/data-accelerator/issues/24) | 0 | 2019-04-18 | 2019-04-18 |
| microsoft/data-accelerator | C# | [Services: Refactor Utilities DotNet projects](https://github.com/microsoft/data-accelerator/issues/21) | 0 | 2019-04-18 | 2019-04-18 |
| microsoft/python-language-server | C# | [Use textEdit instead of insertText for completion](https://github.com/microsoft/python-language-server/issues/800) | 0 | 2019-03-20 | 2019-06-01 |
| microsoft/python-language-server | C# | [Use importlib.import_module() in scrape_module.py](https://github.com/microsoft/python-language-server/issues/799) | 0 | 2019-03-20 | 2019-06-01 |
| microsoft/Trill | C# | [Progressive versions of hopping and tumbling windows](https://github.com/microsoft/Trill/issues/16) | 0 | 2018-12-13 | 2019-03-01 |
| microsoft/service-fabric-client-dotnet | C# | [Move methods that operate on packages to public static classes](https://github.com/microsoft/service-fabric-client-dotnet/issues/14) | 0 | 2018-06-05 | 2018-11-22 |
| microsoft/component-detection | C# | [Investigate `--no-compile` with PipReport detector](https://github.com/microsoft/component-detection/issues/1149) | 1 | 2024-06-04 | 2024-06-06 |
| microsoft/component-detection | C# | [Add osv-scanner.toml configuration to verification tests folders](https://github.com/microsoft/component-detection/issues/1073) | 1 | 2024-04-18 | 2026-09-04 |
| microsoft/component-detection | C# | [Add `FluentAssertions.Analyzers` and fix all warnings](https://github.com/microsoft/component-detection/issues/633) | 1 | 2023-06-29 | 2023-10-26 |
| microsoft/RecursiveExtractor | C# | [Clean up tests using DynamicData](https://github.com/microsoft/RecursiveExtractor/issues/106) | 1 | 2022-12-21 | 2023-01-11 |
| microsoft/component-detection | C# | [Fix analyzer warnings](https://github.com/microsoft/component-detection/issues/202) | 1 | 2022-08-16 | 2025-11-23 |
| microsoft/lignator | C# | [Be able to create a random timestamp](https://github.com/microsoft/lignator/issues/16) | 1 | 2021-05-13 | 2021-05-13 |
| microsoft/qsharp-runtime | C# | [Add new @ShouldFail attribute for unit testing.](https://github.com/microsoft/qsharp-runtime/issues/323) | 1 | 2020-08-06 | 2020-08-18 |
| microsoft/qsharp-compiler | C# | [Code action to open namespace inserts declaration at wrong location when no other opens present](https://github.com/microsoft/qsharp-compiler/issues/394) | 1 | 2020-03-27 | 2020-06-08 |
| microsoft/qsharp-runtime | C# | [Decimals and negative values as Result type when calling Q# op](https://github.com/microsoft/qsharp-runtime/issues/376) | 1 | 2019-10-09 | 2020-11-02 |
| microsoft/Trill | C# | [Ingress data policy: forward-looking outliers](https://github.com/microsoft/Trill/issues/14) | 1 | 2018-12-10 | 2021-07-21 |
| microsoft/service-fabric-client-dotnet | C# | [Add tests for APIs](https://github.com/microsoft/service-fabric-client-dotnet/issues/22) | 1 | 2018-06-08 | 2018-11-22 |
| microsoft/AdaptiveCards | C# | [FactSet spacing property in html host config doesn't work](https://github.com/microsoft/AdaptiveCards/issues/948) | 1 | 2017-11-14 | 2022-02-17 |
| microsoft/WPF-Samples | C# | [Sample Applications Update to Fluent Theme](https://github.com/microsoft/WPF-Samples/issues/680) | 2 | 2025-02-03 | 2026-11-04 |
| microsoft/micronaire | C# | [Automated Azure Deployment](https://github.com/microsoft/micronaire/issues/11) | 2 | 2024-10-14 | 2024-10-21 |
| microsoft/MixedReality-GraphicsTools-Unity | C# | [UV flips up and down on HoloLens2 real device in magnifier function.](https://github.com/microsoft/MixedReality-GraphicsTools-Unity/issues/147) | 2 | 2023-01-19 | 2023-01-30 |
| microsoft/Power-Fx | C# | [Update function](https://github.com/microsoft/Power-Fx/issues/1000) | 2 | 2023-01-18 | 2026-05-14 |
| microsoft/Power-Fx | C# | [Better error message on missing field](https://github.com/microsoft/Power-Fx/issues/389) | 2 | 2022-05-12 | 2022-05-30 |
| microsoft/AttackSurfaceAnalyzer | C# | [Bump Bootstrap to 5.x](https://github.com/microsoft/AttackSurfaceAnalyzer/issues/650) | 2 | 2022-04-16 | 2022-11-17 |
| microsoft/Power-Fx | C# | [Add more .txt tests](https://github.com/microsoft/Power-Fx/issues/283) | 2 | 2022-04-07 | 2026-02-26 |
| microsoft/qsharp-runtime | C# | [Remove binaries in `src/Simulation/Native/` (`*_test` files)](https://github.com/microsoft/qsharp-runtime/issues/959) | 2 | 2022-03-04 | 2023-11-08 |
| microsoft/microsoft-performance-toolkit-sdk | C# | [Create a dotnet template for creating a new Plugin](https://github.com/microsoft/microsoft-performance-toolkit-sdk/issues/190) | 2 | 2022-02-04 | 2022-02-04 |
| microsoft/AzUrlShortener | C# | [Move code to be more OO](https://github.com/microsoft/AzUrlShortener/issues/267) | 2 | 2021-03-05 | 2024-12-23 |
| microsoft/SimpleRemote | C# | [Can't recover from momentary network glitches](https://github.com/microsoft/SimpleRemote/issues/3) | 2 | 2020-10-13 | 2020-10-30 |
| microsoft/Forge | C# | [Allow TreeWalkerSession to call WalkTree multiple times](https://github.com/microsoft/Forge/issues/19) | 2 | 2020-06-25 | 2026-08-07 |
| microsoft/qsharp-compiler | C# | [Code action for replacing deprecated types and callables](https://github.com/microsoft/qsharp-compiler/issues/237) | 2 | 2019-11-07 | 2021-02-12 |
| microsoft/qsharp-runtime | C# | [Use accelerated SWAP kernel to implement Intrinsic.SWAP.](https://github.com/microsoft/qsharp-runtime/issues/44) | 2 | 2019-08-26 | 2021-02-04 |
| microsoft/qsharp-compiler | C# | [Array Range Ellipsis Syntax Suggestions](https://github.com/microsoft/qsharp-compiler/issues/61) | 2 | 2019-07-22 | 2021-02-12 |
| microsoft/Partner-Smart-Office | C# | [Access issue](https://github.com/microsoft/Partner-Smart-Office/issues/55) | 2 | 2018-09-05 | 2021-08-30 |
| microsoft/aspire | C# | [Provide CSV export option in dashboard console logs](https://github.com/microsoft/aspire/issues/11121) | 3 | 2025-08-26 | 2026-07-04 |
| microsoft/micronaire | C# | [Add alternatives to Azure OpenAI models](https://github.com/microsoft/micronaire/issues/9) | 3 | 2024-10-04 | 2026-11-28 |
| microsoft/TinyBlazorAdmin | C# | ["Use This Template" Button missing for me](https://github.com/microsoft/TinyBlazorAdmin/issues/96) | 3 | 2022-12-25 | 2022-12-25 |
| microsoft/qsharp-compiler | C# | [Code actions for wrong capitalization](https://github.com/microsoft/qsharp-compiler/issues/205) | 3 | 2019-10-17 | 2020-10-30 |
| microsoft/qsharp-runtime | C# | [Allow QCTraceSimulator to be passed a PRNG seed](https://github.com/microsoft/qsharp-runtime/issues/30) | 3 | 2019-07-24 | 2019-08-02 |
| microsoft/qsharp-compiler | C# | [Adding textDocument\foldingRange support for the language server](https://github.com/microsoft/qsharp-compiler/issues/66) | 3 | 2019-07-22 | 2021-02-12 |
| microsoft/Partner-Center-PowerShell | C# | [CSP integration sandbox](https://github.com/microsoft/Partner-Center-PowerShell/issues/328) | 4 | 2020-08-31 | 2021-08-30 |
| microsoft/AdaptiveCards | C# | [Should unknown styles throw warnings?](https://github.com/microsoft/AdaptiveCards/issues/2780) | 5 | 2019-04-26 | 2021-11-08 |
| microsoft/micronaire | C# | [Document Build/Deployment Process](https://github.com/microsoft/micronaire/issues/8) | 6 | 2024-10-04 | 2024-10-15 |
| microsoft/Power-Fx | C# | [Implement missing functions in Interpreter ](https://github.com/microsoft/Power-Fx/issues/284) | 6 | 2022-04-07 | 2024-02-16 |
| microsoft/MixedReality-WebRTC | C# | [A way to handle ICE failure](https://github.com/microsoft/MixedReality-WebRTC/issues/594) | 6 | 2020-09-29 | 2021-03-10 |
| microsoft/vs-streamjsonrpc | C# | [Feature request: option\setting to prevent\disallow duplicate methods in targets](https://github.com/microsoft/vs-streamjsonrpc/issues/547) | 6 | 2020-09-10 | 2020-10-12 |
| microsoft/python-language-server | C# | ["python.autoComplete.addBrackets": true adds brackets to imported functions](https://github.com/microsoft/python-language-server/issues/573) | 6 | 2019-01-31 | 2020-09-19 |
| microsoft/Partner-Center-DotNet-Samples | C# | [Partner Consent App Does not Redirect with ADFS](https://github.com/microsoft/Partner-Center-DotNet-Samples/issues/9) | 7 | 2018-12-12 | 2019-05-19 |
| microsoft/aspire | C# | [AzureProvisioner output saves connection strings to user secrets even if it did nothing](https://github.com/microsoft/aspire/issues/3298) | 9 | 2024-03-30 | 2026-10-07 |
| microsoft/qsharp-compiler | C# | [Disable deprecation warnings in deprecated callables and types](https://github.com/microsoft/qsharp-compiler/issues/618) | 10 | 2020-09-11 | 2020-11-03 |
| microsoft/Power-Fx | C# | [Improve recalc engine algorithm ](https://github.com/microsoft/Power-Fx/issues/308) | 12 | 2022-04-14 | 2022-04-19 |
| microsoft/aspire | C# | [Improve Exception Message for Missing Project Metadata Annotation in ResourceContainerImageBuilder.cs](https://github.com/microsoft/aspire/issues/11299) | 15 | 2025-09-09 | 2026-11-04 |
| microsoft/qsharp-compiler | C# | [Code completion doesn't recognize attributes](https://github.com/microsoft/qsharp-compiler/issues/659) | 15 | 2020-10-01 | 2021-09-14 |
| microsoft/qsharp-compiler | C# | [Use consistent tags in documentation comments](https://github.com/microsoft/qsharp-compiler/issues/699) | 21 | 2020-10-22 | 2022-02-14 |
| microsoft/snmalloc | C++ | [Implement accurate size storage for Windows `_msize` and `_recalloc`](https://github.com/microsoft/snmalloc/issues/786) | 0 | 2025-07-02 | 2025-07-02 |
| microsoft/WindowsAppSDK | C++ | [Provide a machine readable releases.json with EOL dates ](https://github.com/microsoft/WindowsAppSDK/issues/4314) | 0 | 2024-04-08 | 2025-06-17 |
| microsoft/machnet | C++ | [Merge `jring_bench` and `jring2_bench` apps.](https://github.com/microsoft/machnet/issues/11) | 0 | 2023-10-04 | 2023-10-04 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for View](https://github.com/microsoft/react-native-windows/issues/11313) | 0 | 2023-02-27 | 2025-06-04 |
| microsoft/CLRInstrumentationEngine | C++ | [DebugWait variable should check on the value of the variable](https://github.com/microsoft/CLRInstrumentationEngine/issues/496) | 0 | 2022-03-23 | 2022-03-23 |
| microsoft/CLRInstrumentationEngine | C++ | [Make MicrosoftInstrumentationEngine_FileLogPath smarter ](https://github.com/microsoft/CLRInstrumentationEngine/issues/486) | 0 | 2022-03-17 | 2022-03-17 |
| microsoft/Microsoft-UI-UIAutomation | C++ | [UiaArray should have a constructor which takes a begin iterator and an end iterator](https://github.com/microsoft/Microsoft-UI-UIAutomation/issues/75) | 0 | 2021-04-28 | 2021-04-28 |
| microsoft/Microsoft-UI-UIAutomation | C++ | [UiaArray should have a convenience `Contains` API which internally just does a local/remote for loop.](https://github.com/microsoft/Microsoft-UI-UIAutomation/issues/74) | 0 | 2021-04-28 | 2021-04-28 |
| microsoft/Microsoft-UI-UIAutomation | C++ | [Provide default constructors for UIA operation abstraction types (where it makes sense)](https://github.com/microsoft/Microsoft-UI-UIAutomation/issues/50) | 0 | 2020-10-21 | 2020-10-21 |
| microsoft/Microsoft-UI-UIAutomation | C++ | [Expose the platform AutomationRemoteOperationResult object from the ResultSet](https://github.com/microsoft/Microsoft-UI-UIAutomation/issues/46) | 0 | 2020-10-15 | 2020-10-15 |
| microsoft/Microsoft-UI-UIAutomation | C++ | [UiaInt's copy ctor should create a new remote copy too](https://github.com/microsoft/Microsoft-UI-UIAutomation/issues/6) | 0 | 2020-05-12 | 2020-10-14 |
| microsoft/glTF-SDK | C++ | [BufferBuilder should calculate Min-Max automatically where required by spec](https://github.com/microsoft/glTF-SDK/issues/11) | 0 | 2018-10-12 | 2024-09-04 |
| microsoft/qdk-chemistry | C++ | [Validate RDM and orbital entropy sizes in wavefunction containers](https://github.com/microsoft/qdk-chemistry/issues/816) | 1 | 2026-11-19 | 2026-11-20 |
| microsoft/react-native-windows | C++ | [Add Functional Tests for Touchable Highlight](https://github.com/microsoft/react-native-windows/issues/12465) | 1 | 2023-11-29 | 2025-05-06 |
| microsoft/react-native-windows | C++ | [Add Functional Tests for Text Component](https://github.com/microsoft/react-native-windows/issues/12464) | 1 | 2023-11-29 | 2025-04-01 |
| microsoft/react-native-windows | C++ | [Add Functional Tests for Switch Component](https://github.com/microsoft/react-native-windows/issues/12463) | 1 | 2023-11-29 | 2025-04-17 |
| microsoft/react-native-windows | C++ | [Add Functional Tests for ScrollView Component](https://github.com/microsoft/react-native-windows/issues/12462) | 1 | 2023-11-29 | 2025-04-01 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for TouchableWithoutFeedback](https://github.com/microsoft/react-native-windows/issues/11312) | 1 | 2023-02-27 | 2025-05-06 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for TouchableOpacity](https://github.com/microsoft/react-native-windows/issues/11311) | 1 | 2023-02-27 | 2025-05-06 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for TextInput](https://github.com/microsoft/react-native-windows/issues/11309) | 1 | 2023-02-27 | 2025-05-06 |
| microsoft/react-native-windows | C++ | [Add E2E Tests for Text](https://github.com/microsoft/react-native-windows/issues/11299) | 1 | 2023-02-24 | 2025-05-06 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for Switch](https://github.com/microsoft/react-native-windows/issues/11298) | 1 | 2023-02-24 | 2025-04-01 |
| microsoft/react-native-windows | C++ | [Add E2E Tests for ScrollView](https://github.com/microsoft/react-native-windows/issues/11296) | 1 | 2023-02-24 | 2025-05-06 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for Pressable](https://github.com/microsoft/react-native-windows/issues/11295) | 1 | 2023-02-24 | 2025-04-01 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for FlatList](https://github.com/microsoft/react-native-windows/issues/11277) | 1 | 2023-02-23 | 2025-04-01 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for Button](https://github.com/microsoft/react-native-windows/issues/11198) | 1 | 2023-02-10 | 2025-05-06 |
| microsoft/react-native-windows | C++ | [Add Windows as a platform filter to redesigned RNTester](https://github.com/microsoft/react-native-windows/issues/6314) | 1 | 2020-10-23 | 2024-10-04 |
| microsoft/MSIX-PackageSupportFramework | C++ | [config.json is too generic of a name and results in conflicts with exising software](https://github.com/microsoft/MSIX-PackageSupportFramework/issues/68) | 1 | 2019-06-03 | 2020-08-25 |
| microsoft/cppgraphqlgen | C++ | [Suggestion:  Clearer schemagen error messages](https://github.com/microsoft/cppgraphqlgen/issues/300) | 2 | 2024-05-28 | 2026-12-03 |
| microsoft/react-native-windows | C++ | [Add E2E Snapshot Tests for TouchableHighlight](https://github.com/microsoft/react-native-windows/issues/11310) | 2 | 2023-02-27 | 2026-11-16 |
| microsoft/react-native-windows | C++ | [Support Platform.constants['Release']](https://github.com/microsoft/react-native-windows/issues/11012) | 2 | 2022-12-15 | 2026-01-14 |
| microsoft/glTF-SDK | C++ | [Missing cmake documentation](https://github.com/microsoft/glTF-SDK/issues/70) | 2 | 2021-01-10 | 2024-09-04 |
| microsoft/Azure-Kinect-Sensor-SDK | C++ | [SDK should detect and gracefully fail on CPUs that do not support SSE 4.1](https://github.com/microsoft/Azure-Kinect-Sensor-SDK/issues/324) | 2 | 2019-05-03 | 2019-11-09 |
| microsoft/glTF-SDK | C++ | [<unordered_set> is used for extensionsUsed/Required leading to slightly different output on different platforms](https://github.com/microsoft/glTF-SDK/issues/39) | 2 | 2019-04-17 | 2024-09-04 |
| microsoft/Azure-Kinect-Sensor-SDK | C++ | [Add a structure in the API for BGRA pixel definition](https://github.com/microsoft/Azure-Kinect-Sensor-SDK/issues/146) | 2 | 2019-03-14 | 2023-04-14 |
| microsoft/Extensible-Storage-Engine | C++ | [Give list of small features and/or bugs that community developers could try out.](https://github.com/microsoft/Extensible-Storage-Engine/issues/28) | 3 | 2023-03-25 | 2023-03-26 |
| microsoft/llvm-mctoll | C++ | [Unable to raise arm binary containing an array](https://github.com/microsoft/llvm-mctoll/issues/170) | 3 | 2022-05-19 | 2022-05-23 |
| microsoft/glTF-SDK | C++ | [Deserialize raises GLTFException: Unknown Schema uri glTFProperty.schema.jso](https://github.com/microsoft/glTF-SDK/issues/72) | 3 | 2021-02-13 | 2024-09-04 |
| microsoft/llvm-mctoll | C++ | [Failure to raise binaries of Csmith-generated sources](https://github.com/microsoft/llvm-mctoll/issues/166) | 4 | 2022-02-18 | 2022-02-28 |
| microsoft/glTF-SDK | C++ | [Add build instructions](https://github.com/microsoft/glTF-SDK/issues/92) | 4 | 2021-12-30 | 2024-09-04 |
| microsoft/glTF-SDK | C++ | [cmake documentation, install for iOS app](https://github.com/microsoft/glTF-SDK/issues/87) | 4 | 2021-10-04 | 2024-09-04 |
| microsoft/react-native-macos | C++ | [calling .blur() on TextInput doesn't work](https://github.com/microsoft/react-native-macos/issues/913) | 6 | 2021-11-24 | 2025-10-24 |
| microsoft/terminal | C++ | [Quake Mode reveal animation tears/flickers](https://github.com/microsoft/terminal/issues/12293) | 7 | 2022-01-30 | 2025-04-25 |
| microsoft/terminal | C++ | [Polish Commandline Help MessageBox to be at least like, but at best better than,  `msiexec /?`](https://github.com/microsoft/terminal/issues/4134) | 8 | 2020-01-07 | 2026-06-24 |
| microsoft/T-MAC | C++ | [8gen3 T-MAC cpu performance issue](https://github.com/microsoft/T-MAC/issues/32) | 9 | 2024-08-29 | 2024-09-03 |
| microsoft/terminal | C++ | [Feature Request: CornerRadius on Cursor Shape](https://github.com/microsoft/terminal/issues/1446) | 9 | 2019-06-22 | 2026-02-09 |
| microsoft/terminal | C++ | [Mouse panning (middle-button scrolling)](https://github.com/microsoft/terminal/issues/1701) | 10 | 2019-06-28 | 2026-08-02 |
| microsoft/terminal | C++ | [Exiting from Full Screen mode incorrectly restores window size](https://github.com/microsoft/terminal/issues/351) | 11 | 2019-01-17 | 2026-10-12 |
| microsoft/terminal | C++ | [Support random color scheme, pseudocode [ scheme = rand(settings.schemes) ]](https://github.com/microsoft/terminal/issues/9422) | 12 | 2021-03-09 | 2026-04-27 |
| microsoft/terminal | C++ | [x:Bind not Binding](https://github.com/microsoft/terminal/issues/11767) | 13 | 2021-11-16 | 2026-09-26 |
| microsoft/terminal | C++ | [Inconsistent gutters/margins on HiDPI displays with `snapToGridOnResize`](https://github.com/microsoft/terminal/issues/4175) | 17 | 2020-01-10 | 2026-11-11 |
| microsoft/terminal | C++ | [Notice in UI on updating the Terminal app + Fix a Release Notes link to point to the actual release page and not generic releases page](https://github.com/microsoft/terminal/issues/12886) | 18 | 2022-04-11 | 2026-10-05 |
| microsoft/terminal | C++ | [Add functionality to settings `Open JSON file` entry to open the settings.json parent folder in Explorer](https://github.com/microsoft/terminal/issues/12382) | 19 | 2022-02-04 | 2026-10-13 |
| microsoft/terminal | C++ | [wt new-tab open near current tab](https://github.com/microsoft/terminal/issues/14687) | 22 | 2023-01-16 | 2026-11-02 |
| microsoft/terminal | C++ | [Add icon to profile title on settings UI](https://github.com/microsoft/terminal/issues/9694) | 30 | 2021-04-02 | 2026-10-01 |
| microsoft/microsoft-ui-xaml | C++ | [CheckBox & RadioButton labels become off-center when text scaling >= ~150%.](https://github.com/microsoft/microsoft-ui-xaml/issues/1520) | 30 | 2019-10-31 | 2026-11-27 |
| microsoft/terminal | C++ | [Mica Alt](https://github.com/microsoft/terminal/issues/17650) | 31 | 2024-08-02 | 2026-11-02 |
| godotengine/emacs-gdscript-mode | Emacs Lisp | [Rewrite gdscript-imenu to provide GDScript-specific tables](https://github.com/godotengine/emacs-gdscript-mode/issues/89) | 0 | 2020-09-08 | 2020-09-08 |
| godotengine/emacs-gdscript-mode | Emacs Lisp | [Buffer does not revert or update instantly after formatting buffer](https://github.com/godotengine/emacs-gdscript-mode/issues/88) | 3 | 2020-09-03 | 2020-09-10 |
| godotengine/godot-benchmarks | GDScript | [[Call to Action] Benchmarks for the benchmark server](https://github.com/godotengine/godot-benchmarks/issues/36) | 5 | 2023-10-13 | 2024-06-24 |
| godotengine/godot-benchmarks | GDScript | [[TRACKER] Benchmarks to create](https://github.com/godotengine/godot-benchmarks/issues/11) | 11 | 2022-08-09 | 2024-04-30 |
| microsoft/retina | Go | [Remove the Global Logger](https://github.com/microsoft/retina/issues/585) | 0 | 2024-08-07 | 2025-01-24 |
| microsoft/go-mssqldb | Go | [ColumnType methods panic when unsupported](https://github.com/microsoft/go-mssqldb/issues/31) | 0 | 2022-05-31 | 2023-05-22 |
| microsoft/ethr | Go | [Add support for HTTP latency testing](https://github.com/microsoft/ethr/issues/58) | 0 | 2018-12-28 | 2018-12-28 |
| hashicorp/packer-plugin-azure | Go | [Option to delete secret when build_key_vault_name is supplied](https://github.com/hashicorp/packer-plugin-azure/issues/506) | 0 | 2025-07-01 | 2025-07-04 |
| hashicorp/vault-secrets-operator | Go | [Add allowedNamespaces spec to helm chart values.yaml](https://github.com/hashicorp/vault-secrets-operator/issues/426) | 0 | 2023-10-24 | 2023-10-25 |
| hashicorp/pandora | Go | [tools/generator-terraform: validation function on lists/sets](https://github.com/hashicorp/pandora/issues/1514) | 0 | 2022-09-16 | 2022-09-16 |
| hashicorp/consul-template | Go | [Feature: parseInt and parseFloat should handle json.Number](https://github.com/hashicorp/consul-template/issues/1584) | 0 | 2022-05-25 | 2022-05-25 |
| hashicorp/consul-terraform-sync | Go | [Output URL of Terraform Cloud run on create task failure](https://github.com/hashicorp/consul-terraform-sync/issues/700) | 0 | 2022-02-17 | 2022-05-09 |
| hashicorp/waypoint-plugin-examples | Go | [filepath plugin deploy will remove all file in ./deployment directory after 3 times deploy](https://github.com/hashicorp/waypoint-plugin-examples/issues/21) | 0 | 2022-02-17 | 2022-07-13 |
| hashicorp/consul-terraform-sync | Go | [Remove deprecated workspace_prefix in v0.8.0](https://github.com/hashicorp/consul-terraform-sync/issues/648) | 0 | 2022-01-31 | 2022-05-09 |
| hashicorp/pandora | Go | [go-sdk: generate tests for the Validate ID functions](https://github.com/hashicorp/pandora/issues/462) | 0 | 2021-11-11 | 2021-11-11 |
| hashicorp/terraform-provider-azurerm | Go | [Support for allow_blob_public_access and min_tls_version on azurerm_storage_account in additional Cloud Environments](https://github.com/hashicorp/terraform-provider-azurerm/issues/14090) | 0 | 2021-11-08 | 2022-03-30 |
| hashicorp/packer-plugin-docker | Go | [Docker builder documentation is incorrect (fix_upload_owner)](https://github.com/hashicorp/packer-plugin-docker/issues/64) | 0 | 2021-08-04 | 2021-08-18 |
| hashicorp/packer-plugin-lxd | Go | [Proposal: A dedicated lxc-exec provisioner](https://github.com/hashicorp/packer-plugin-lxd/issues/17) | 0 | 2021-07-10 | 2021-08-18 |
| hashicorp/terraform-provider-azurerm | Go | [Provide enable_non_ssl_port  and primary_access_key attribute for azurem_enterprise_Redis_cluster](https://github.com/hashicorp/terraform-provider-azurerm/issues/12475) | 0 | 2021-07-05 | 2021-07-14 |
| hashicorp/packer-plugin-vagrant | Go | [Vagrant builder: Update box if exists](https://github.com/hashicorp/packer-plugin-vagrant/issues/8) | 0 | 2021-04-21 | 2021-08-18 |
| hashicorp/packer-plugin-hyperv | Go | ["strconv.ParseUint: parsing "0 0": invalid syntax" when Hyper-V VM with same name is already running](https://github.com/hashicorp/packer-plugin-hyperv/issues/18) | 0 | 2021-04-21 | 2021-08-18 |
| hashicorp/packer-plugin-ansible | Go | [[provisioner/ansible] roles_path is not taken into account](https://github.com/hashicorp/packer-plugin-ansible/issues/29) | 0 | 2021-04-16 | 2021-04-16 |
| hashicorp/packer-plugin-ansible | Go | [Feature: More control over argument order for ansible provisioner](https://github.com/hashicorp/packer-plugin-ansible/issues/27) | 0 | 2021-04-16 | 2021-04-16 |
| hashicorp/packer-plugin-ansible | Go | [Ansible-remote Extra Vars](https://github.com/hashicorp/packer-plugin-ansible/issues/20) | 0 | 2021-04-16 | 2021-04-16 |
| hashicorp/packer-plugin-ansible | Go | [clean up .ansible dir left behind in ~/ ](https://github.com/hashicorp/packer-plugin-ansible/issues/18) | 0 | 2021-04-16 | 2021-04-16 |
| hashicorp/packer-plugin-amazon | Go | [Accept `user-data` as a json object](https://github.com/hashicorp/packer-plugin-amazon/issues/6) | 0 | 2021-03-29 | 2021-03-29 |
| hashicorp/consul-template | Go | [Consistent template identifier](https://github.com/hashicorp/consul-template/issues/1381) | 0 | 2020-05-12 | 2020-05-12 |
| hashicorp/vault-k8s | Go | [Verify injector works on Minishift](https://github.com/hashicorp/vault-k8s/issues/38) | 0 | 2020-01-08 | 2020-01-22 |
| mattermost/mattermost-plugin-mscalendar | Go | [Improve layout of `viewcal` command](https://github.com/mattermost/mattermost-plugin-mscalendar/issues/325) | 0 | 2023-08-31 | 2023-08-31 |
| mattermost/mattermost-plugin-mscalendar | Go | [Review `viewcal` command dates or help text](https://github.com/mattermost/mattermost-plugin-mscalendar/issues/315) | 0 | 2023-08-31 | 2023-08-31 |
| mattermost/release-bot | Go | [Improve Bot Metrics](https://github.com/mattermost/release-bot/issues/4) | 0 | 2022-09-06 | 2022-09-06 |
| mattermost/ops-tool | Go | [Integrate GitLab with Ops Tool](https://github.com/mattermost/ops-tool/issues/32) | 0 | 2022-08-08 | 2022-10-04 |
| mattermost/notice-file-generator | Go | [Missing dependencies for mattermost-focalboard project](https://github.com/mattermost/notice-file-generator/issues/11) | 0 | 2022-07-25 | 2022-07-25 |
| mattermost/notice-file-generator | Go | [Unrecognized imports for mattermost-server](https://github.com/mattermost/notice-file-generator/issues/10) | 0 | 2022-07-25 | 2022-07-25 |
| mattermost/ops-tool | Go | [Mattermost go client usage](https://github.com/mattermost/ops-tool/issues/30) | 0 | 2022-07-08 | 2022-08-15 |
| mattermost/ops-tool | Go | [Add data_source support so Dialog Options will be dynamic](https://github.com/mattermost/ops-tool/issues/29) | 0 | 2022-07-08 | 2022-08-15 |
| mattermost/ops-tool | Go | [Add Support For Multiple Slash Commands](https://github.com/mattermost/ops-tool/issues/27) | 0 | 2022-07-08 | 2022-07-08 |
| mattermost/ops-tool | Go | [Configure Mattermost Server on Startup](https://github.com/mattermost/ops-tool/issues/26) | 0 | 2022-07-08 | 2022-07-08 |
| mattermost/mattermost-plugin-wrangler | Go | [With Mattermost v7.1 the reactions table has a channelid column](https://github.com/mattermost/mattermost-plugin-wrangler/issues/136) | 0 | 2022-07-07 | 2022-08-02 |
| mattermost/ops-tool | Go | [Remove external shell script support](https://github.com/mattermost/ops-tool/issues/23) | 0 | 2022-06-27 | 2022-08-19 |
| mattermost/mattermost-plugin-demo | Go | [Make an example of using the Custom Status plugin API methods](https://github.com/mattermost/mattermost-plugin-demo/issues/146) | 0 | 2021-08-17 | 2021-10-02 |
| mattermost/mattermost-plugin-mscalendar | Go | [Any user-facing error messages should be user-friendly](https://github.com/mattermost/mattermost-plugin-mscalendar/issues/189) | 0 | 2020-09-07 | 2021-10-02 |
| mattermost/mattermost-plugin-github | Go | [Investigate proper parsing of API errors on webapp side](https://github.com/mattermost/mattermost-plugin-github/issues/337) | 0 | 2020-07-28 | 2021-10-02 |
| mattermost/mattermost-plugin-github | Go | [Render markdown in tooltip with post-utils, instead of ReactMarkdown](https://github.com/mattermost/mattermost-plugin-github/issues/327) | 0 | 2020-07-12 | 2021-10-02 |
| mattermost/mattermost-plugin-community | Go | [Add slash command autocomplete functionality](https://github.com/mattermost/mattermost-plugin-community/issues/16) | 0 | 2020-06-10 | 2021-10-02 |
| mattermost/mattermost-plugin-confluence | Go | [Support notifications to users "watching" in Confluence](https://github.com/mattermost/mattermost-plugin-confluence/issues/50) | 0 | 2020-05-05 | 2025-03-26 |
| mattermost/mattermost-plugin-confluence | Go | [Add per user Authentication for Confluence](https://github.com/mattermost/mattermost-plugin-confluence/issues/49) | 0 | 2020-05-04 | 2025-03-26 |
| mattermost/mattermost-plugin-mscalendar | Go | [Allow "create event" command to accept spaces in values](https://github.com/mattermost/mattermost-plugin-mscalendar/issues/97) | 0 | 2020-04-26 | 2021-10-02 |
| mattermost/mattermost-plugin-mscalendar | Go | [Add mapped Mattermost users as attendees in CreateEvent API method](https://github.com/mattermost/mattermost-plugin-mscalendar/issues/28) | 0 | 2020-01-29 | 2021-10-02 |
| microsoft/sbi | Go | [Add Azure Linux 4 GA images to nightly scan](https://github.com/microsoft/sbi/issues/124) | 1 | 2026-11-19 | 2026-11-26 |
| hashicorp/packer-plugin-googlecompute | Go | [Add disk_attachment labels](https://github.com/hashicorp/packer-plugin-googlecompute/issues/210) | 1 | 2024-02-28 | 2026-07-26 |
| hashicorp/packer-plugin-azure | Go | [Improve error messaging for "Managed Images not supporting ARM64 images error"](https://github.com/hashicorp/packer-plugin-azure/issues/367) | 1 | 2024-01-25 | 2024-08-28 |
| hashicorp/waypoint | Go | [Show job created time in CLI output](https://github.com/hashicorp/waypoint/issues/4293) | 1 | 2022-12-08 | 2023-05-24 |
| hashicorp/waypoint | Go | [Makefile: Add a make target to generate changelog text files](https://github.com/hashicorp/waypoint/issues/3219) | 1 | 2022-04-13 | 2022-04-21 |
| hashicorp/packer-plugin-sdk | Go | [Implement DownloadDir for chroot](https://github.com/hashicorp/packer-plugin-sdk/issues/89) | 1 | 2021-11-12 | 2021-11-17 |
| hashicorp/terraform-provider-azurerm | Go | [Product Description Mandatory Field in azurerm_api_management_product](https://github.com/hashicorp/terraform-provider-azurerm/issues/13856) | 1 | 2021-10-22 | 2023-07-19 |
| hashicorp/waypoint | Go | [deploy with docker from private registry does not honor docker config](https://github.com/hashicorp/waypoint/issues/2243) | 1 | 2021-09-07 | 2021-09-08 |
| hashicorp/packer-plugin-ansible | Go | [ansible-local provisioner doesn't support `ansible_env_vars`](https://github.com/hashicorp/packer-plugin-ansible/issues/50) | 1 | 2021-06-16 | 2021-06-29 |
| hashicorp/packer-plugin-lxc | Go | [Configure rootfs export to not include `rootfs/` in the output .tar.gz](https://github.com/hashicorp/packer-plugin-lxc/issues/7) | 1 | 2021-04-28 | 2023-09-06 |
| hashicorp/packer-plugin-openstack | Go | [openstack builder hangs when using use_blockstorage_volume if volume size is too small](https://github.com/hashicorp/packer-plugin-openstack/issues/20) | 1 | 2021-04-21 | 2021-04-21 |
| hashicorp/packer-plugin-qemu | Go | [Add serial mode in qemu builder](https://github.com/hashicorp/packer-plugin-qemu/issues/5) | 1 | 2021-04-19 | 2021-04-23 |
| hashicorp/terraform-provider-azurerm | Go | [Can't deploy terraform azure rm batch account with Public network access disable](https://github.com/hashicorp/terraform-provider-azurerm/issues/11311) | 1 | 2021-04-13 | 2023-07-19 |
| hashicorp/terraform-provider-azurerm | Go | [Support for compression/format in azurerm_data_factory_dataset_azure_blob](https://github.com/hashicorp/terraform-provider-azurerm/issues/8418) | 1 | 2020-09-10 | 2026-08-31 |
| hashicorp/terraform-plugin-sdk | Go | [Add better error message if a `DefaultFunc` is used for `Default`](https://github.com/hashicorp/terraform-plugin-sdk/issues/420) | 1 | 2020-04-29 | 2026-08-26 |
| hashicorp/terraform-provider-azurerm | Go | [Azure Data Lake Store output for Stream Analytics](https://github.com/hashicorp/terraform-provider-azurerm/issues/3818) | 1 | 2019-07-09 | 2022-08-23 |
| hashicorp/terraform-provider-azurerm | Go | [New Resource: azurerm_automation_dsc_compilationjob](https://github.com/hashicorp/terraform-provider-azurerm/issues/2696) | 1 | 2019-01-17 | 2025-01-06 |
| hashicorp/consul-template | Go | [Trace logging printed while not using verbose logging](https://github.com/hashicorp/consul-template/issues/1068) | 1 | 2018-02-07 | 2018-07-31 |
| mattermost/mattermost-plugin-wrangler | Go | [Wrangling a post does not bring followers over to the new thread](https://github.com/mattermost/mattermost-plugin-wrangler/issues/135) | 1 | 2022-07-05 | 2024-11-22 |
| mattermost/mattermost-plugin-nps | Go | [Use SiteURL for all calls from the webapp](https://github.com/mattermost/mattermost-plugin-nps/issues/70) | 1 | 2020-07-21 | 2021-10-02 |
| mattermost/mattermost-plugin-github | Go | [Use custom post type to display TODO list](https://github.com/mattermost/mattermost-plugin-github/issues/86) | 1 | 2019-06-04 | 2021-10-02 |
| microsoft/retina | Go | [optimize build pipeline to minimize code duplication. ](https://github.com/microsoft/retina/issues/137) | 2 | 2024-03-25 | 2026-11-07 |
| microsoft/retina | Go | [Support scheduling distributed captures](https://github.com/microsoft/retina/issues/88) | 2 | 2024-03-20 | 2025-01-24 |
| hashicorp/terraform-provider-aws | Go | [aws_quicksight_dashboard / aws_quicksight_analysis: scatter_plot_categorically_aggregated_field_wells missing label block](https://github.com/hashicorp/terraform-provider-aws/issues/46529) | 2 | 2026-02-17 | 2026-03-12 |
| hashicorp/packer-plugin-azure | Go | [Create a technical document giving detailed steps on how to configure Packer to use private Azure vNet with public IP](https://github.com/hashicorp/packer-plugin-azure/issues/503) | 2 | 2025-06-24 | 2025-06-27 |
| hashicorp/packer-plugin-openstack | Go | [Verify checksums of images imported via external_source_image_url](https://github.com/hashicorp/packer-plugin-openstack/issues/116) | 2 | 2023-11-23 | 2023-11-28 |
| hashicorp/copywrite | Go | [Support overriding `ensureCorrectName` (e.g. support `LICENSE.md` instead of `LICENSE`)](https://github.com/hashicorp/copywrite/issues/101) | 2 | 2023-10-27 | 2023-10-31 |
| hashicorp/packer-plugin-qemu | Go | [Support multiple accelerators](https://github.com/hashicorp/packer-plugin-qemu/issues/160) | 2 | 2023-10-05 | 2025-11-08 |
| hashicorp/waypoint | Go | [CLI: DRY up how the CLI shows deployment and release URLs](https://github.com/hashicorp/waypoint/issues/4209) | 2 | 2022-11-17 | 2023-01-13 |
| hashicorp/terraform-provider-azurerm | Go | [r/data_factory_linked_service_postgresql: export `key_vault_connection_string`](https://github.com/hashicorp/terraform-provider-azurerm/issues/16500) | 2 | 2022-04-21 | 2026-11-29 |
| hashicorp/waypoint | Go | [Configurable VPC for `aws-lambda` deployments](https://github.com/hashicorp/waypoint/issues/3036) | 2 | 2022-02-22 | 2022-05-15 |
| hashicorp/waypoint | Go | [feature: create iam role if does not exist in aws-lambda deploy plugin](https://github.com/hashicorp/waypoint/issues/2885) | 2 | 2022-01-06 | 2022-07-13 |
| hashicorp/waypoint | Go | [Access Control: aws-ecs alb-stanza security_group_ids parameter](https://github.com/hashicorp/waypoint/issues/2806) | 2 | 2021-12-06 | 2021-12-12 |
| hashicorp/waypoint | Go | [Support Nomad deployment constraint](https://github.com/hashicorp/waypoint/issues/1613) | 2 | 2021-06-07 | 2021-10-29 |
| hashicorp/terraform-provider-azurerm | Go | [azurerm_virtual_machine_data_disk_attachment.create_option does not support Copy or FromImage](https://github.com/hashicorp/terraform-provider-azurerm/issues/12032) | 2 | 2021-06-01 | 2023-07-19 |
| hashicorp/terraform-provider-vault | Go | [jwt_validation_pubkeys detects a whitespace diff when key hasn't changed](https://github.com/hashicorp/terraform-provider-vault/issues/1055) | 2 | 2021-05-19 | 2023-07-10 |
| hashicorp/terraform-provider-azurerm | Go | [New Data Source: `azurerm_cdn_endpoint`](https://github.com/hashicorp/terraform-provider-azurerm/issues/8243) | 2 | 2020-08-25 | 2026-04-16 |
| hashicorp/packer | Go | [Add a "Building Windows Images with AWS Session Manager" guide](https://github.com/hashicorp/packer/issues/9464) | 2 | 2020-06-22 | 2025-10-04 |
| hashicorp/terraform-provider-azurerm | Go | [Add dividePerInstance to Autoscale Metric Trigger](https://github.com/hashicorp/terraform-provider-azurerm/issues/6327) | 2 | 2020-04-01 | 2021-08-10 |
| hashicorp/terraform-provider-azurerm | Go | [Changes are planned unnecessarily due to whitespace diffs when using file() function](https://github.com/hashicorp/terraform-provider-azurerm/issues/5500) | 2 | 2020-01-23 | 2024-02-08 |
| mattermost/mattermost-plugin-github | Go | [Show author of PR/issue in link tooltip](https://github.com/mattermost/mattermost-plugin-github/issues/439) | 2 | 2021-04-22 | 2024-11-26 |
| mattermost/mattermost-plugin-github | Go | [Support filtering of repositories in RHS](https://github.com/mattermost/mattermost-plugin-github/issues/265) | 2 | 2020-05-13 | 2026-02-17 |
| mattermost/mattermost-plugin-mscalendar | Go | [Improve Daily Summary weekday setup](https://github.com/mattermost/mattermost-plugin-mscalendar/issues/56) | 2 | 2020-03-16 | 2021-10-02 |
| microsoft/TypeScript | Go | [Incorrect error message when ASI errors involve a nonstandard newline](https://github.com/microsoft/TypeScript/issues/65433) | 3 | 2026-11-10 | 2026-11-17 |
| microsoft/retina | Go | [Pod level metrics for drop may miss localCtx labels](https://github.com/microsoft/retina/issues/80) | 3 | 2024-03-20 | 2026-09-15 |
| hashicorp/terraform-provider-aws | Go | [r/aws_guardduty_publishing_destination: Add `expected_bucket_owner`](https://github.com/hashicorp/terraform-provider-aws/issues/51031) | 3 | 2026-11-16 | 2026-11-29 |
| hashicorp/terraform-provider-aws | Go | [data/aws_bedrock_foundation_model: modelLifecycle attribute not exposed](https://github.com/hashicorp/terraform-provider-aws/issues/47779) | 3 | 2026-05-06 | 2026-05-31 |
| hashicorp/terraform-provider-aws | Go | [aws_fms_policy resource_tag_logical_operator not correctly displaying diff during a plan](https://github.com/hashicorp/terraform-provider-aws/issues/47771) | 3 | 2026-05-05 | 2026-10-15 |
| hashicorp/terraform-provider-aws | Go | [Add private DNS endpoint attribute to `aws_dsql_cluster` resource](https://github.com/hashicorp/terraform-provider-aws/issues/47596) | 3 | 2026-04-23 | 2026-11-29 |
| hashicorp/terraform-provider-aws | Go | [[EMR on EKS] aws_emrcontainers_job_template: add support for job_template_data.parameter_configuration](https://github.com/hashicorp/terraform-provider-aws/issues/46502) | 3 | 2026-02-16 | 2026-04-28 |
| hashicorp/terraform-provider-aws | Go | [aws_transfer_server::identity_provider_type causes replacement](https://github.com/hashicorp/terraform-provider-aws/issues/46229) | 3 | 2026-01-30 | 2026-02-27 |
| hashicorp/terraform-provider-aws | Go | [Unable to update a RAM share to use the latest version of a custom permission](https://github.com/hashicorp/terraform-provider-aws/issues/46219) | 3 | 2026-01-29 | 2026-03-23 |
| hashicorp/terraform-provider-aws | Go | [Can't update aws_controltower_baseline resource version](https://github.com/hashicorp/terraform-provider-aws/issues/45871) | 3 | 2026-01-08 | 2026-10-08 |
| hashicorp/terraform-provider-aws | Go | [iot_topic_rule CloudWatch metric timestamp Wrong validator](https://github.com/hashicorp/terraform-provider-aws/issues/45375) | 3 | 2025-12-03 | 2026-11-29 |
| hashicorp/terraform-provider-kubernetes | Go | [Helper function for creating `env` name/value pair list from a map.](https://github.com/hashicorp/terraform-provider-kubernetes/issues/2767) | 3 | 2025-08-15 | 2026-06-11 |
| hashicorp/terraform-provider-aws | Go | [aws_pipes_pipe resource does not support target Timestream for Live Analytics](https://github.com/hashicorp/terraform-provider-aws/issues/42400) | 3 | 2025-04-28 | 2026-11-29 |
| hashicorp/terraform-provider-aws | Go | [[Bug]: SageMaker App Image Config: API rejects valid UID/GID pairs defined in provider schema](https://github.com/hashicorp/terraform-provider-aws/issues/40976) | 3 | 2025-01-17 | 2025-03-19 |
| hashicorp/terraform-provider-aws | Go | [[Docs]: Document necessary dependency between aws_eks_access_entry and aws_eks_access_policy_association](https://github.com/hashicorp/terraform-provider-aws/issues/40951) | 3 | 2025-01-15 | 2026-11-29 |
| hashicorp/terraform-provider-aws | Go | [[Docs]: A notation may cause confusion in import exmaple](https://github.com/hashicorp/terraform-provider-aws/issues/40935) | 3 | 2025-01-15 | 2026-10-15 |
| hashicorp/terraform-provider-aws | Go | [[Enhancement]: Request warning for possible OpenSearch blue/green deployments](https://github.com/hashicorp/terraform-provider-aws/issues/40045) | 3 | 2024-11-07 | 2026-11-29 |
| hashicorp/terraform-provider-aws | Go | [[Enhancement]: aws_sagemaker_domain add Hidden Image Versions options to the studio_web_portal_settings](https://github.com/hashicorp/terraform-provider-aws/issues/39876) | 3 | 2024-10-24 | 2025-02-27 |
| hashicorp/terraform-provider-vault | Go | [Update vault_kubernetes_auth_backend_role Resource to support allowed_kubernetes_namespace_selector Field](https://github.com/hashicorp/terraform-provider-vault/issues/1882) | 3 | 2023-06-02 | 2024-10-29 |
| hashicorp/terraform-provider-azurerm | Go | [Support for azurerm_relay_namespace/azurerm_relay_hybrid_connection data sources](https://github.com/hashicorp/terraform-provider-azurerm/issues/21144) | 3 | 2023-03-27 | 2026-11-29 |
| hashicorp/terraform-provider-azurerm | Go | [azurerm_firewall_policy Example Usage Improvement](https://github.com/hashicorp/terraform-provider-azurerm/issues/15585) | 3 | 2022-02-24 | 2026-12-02 |
| hashicorp/terraform-provider-azurerm | Go | [Private endpoint for databricks example has incorrect DNS resources](https://github.com/hashicorp/terraform-provider-azurerm/issues/14564) | 3 | 2021-12-09 | 2026-03-31 |
| hashicorp/consul | Go | [Add UI dashboard template URL placeholder field: Service.Namespace](https://github.com/hashicorp/consul/issues/11324) | 3 | 2021-10-14 | 2026-07-10 |
| hashicorp/terraform-provider-azurerm | Go | [Support for azurerm_notification_hub_namespace_authorization_rule](https://github.com/hashicorp/terraform-provider-azurerm/issues/13270) | 3 | 2021-09-08 | 2023-03-02 |
| hashicorp/terraform-provider-azurerm | Go | [Unable to configure the JAVASCRIPT SOURCE MAP BLOB STORAGE URL property for application insights](https://github.com/hashicorp/terraform-provider-azurerm/issues/13255) | 3 | 2021-09-07 | 2026-07-27 |
| hashicorp/terraform-provider-azurerm | Go | [ data source for  "azurerm_purview_account"](https://github.com/hashicorp/terraform-provider-azurerm/issues/13038) | 3 | 2021-08-17 | 2022-08-12 |
| hashicorp/terraform-provider-azurerm | Go | [Support for azurerm_api_management_api_operation missing Tag parameter](https://github.com/hashicorp/terraform-provider-azurerm/issues/12580) | 3 | 2021-07-13 | 2021-08-27 |
| hashicorp/packer-plugin-sdk | Go | [Whenever bootstrap files hosted in the http_directory are accessed, it should show in the logs](https://github.com/hashicorp/packer-plugin-sdk/issues/50) | 3 | 2021-04-05 | 2023-06-22 |
| hashicorp/terraform-provider-azurerm | Go | [Support for Azure Data Factory Linked Service for HTTP](https://github.com/hashicorp/terraform-provider-azurerm/issues/8005) | 3 | 2020-08-04 | 2024-06-12 |
| hashicorp/consul-template | Go | [Support log-level as an environment variable](https://github.com/hashicorp/consul-template/issues/1328) | 3 | 2019-12-18 | 2021-04-27 |
| mattermost/mattermost-plugin-servicenow | Go | [Only allow user to select channels to add subscriptions to in which they are channel admins](https://github.com/mattermost/mattermost-plugin-servicenow/issues/188) | 3 | 2023-06-14 | 2026-04-08 |
| mattermost/mattermost-plugin-nps | Go | [JS error when telling Surveybot to disable the survey on old post](https://github.com/mattermost/mattermost-plugin-nps/issues/81) | 3 | 2020-11-29 | 2021-10-02 |
| mattermost/mattermost-plugin-zoom | Go | [Synch Status: When on a Zoom call, show as “Busy”](https://github.com/mattermost/mattermost-plugin-zoom/issues/170) | 3 | 2020-10-02 | 2022-06-13 |
| mattermost/mattermost-plugin-github | Go | [Register autolinks for GitHub URLs](https://github.com/mattermost/mattermost-plugin-github/issues/269) | 3 | 2020-05-13 | 2021-10-02 |
| hashicorp/terraform-provider-aws | Go | [`aws_backup_selection`: Clarify interaction between `resources` and `selection_tag` when `resources` includes a wildcard](https://github.com/hashicorp/terraform-provider-aws/issues/49829) | 4 | 2026-09-03 | 2026-11-29 |
| hashicorp/terraform-provider-aws | Go | [aws_s3tables_table_replication: Create fails with "A version token is not specified"](https://github.com/hashicorp/terraform-provider-aws/issues/46675) | 4 | 2026-02-26 | 2026-10-15 |
| hashicorp/terraform-provider-aws | Go | [aws_efs_replication_configuration is missing role-arn for cross-account-replication](https://github.com/hashicorp/terraform-provider-aws/issues/42814) | 4 | 2025-05-30 | 2026-11-16 |
| hashicorp/terraform-provider-aws | Go | [aws_ec2_transit_gateway_route_table_association support for timeouts block](https://github.com/hashicorp/terraform-provider-aws/issues/42705) | 4 | 2025-05-21 | 2025-05-23 |
| hashicorp/terraform-provider-aws | Go | [[Docs]: quicksight_data_source](https://github.com/hashicorp/terraform-provider-aws/issues/41672) | 4 | 2025-03-05 | 2025-04-08 |
| hashicorp/terraform-provider-aws | Go | [[Bug]: aws_backup_selection `selection_tag` and `resources` do not interact as expected](https://github.com/hashicorp/terraform-provider-aws/issues/41274) | 4 | 2025-02-07 | 2025-02-15 |
| hashicorp/terraform-provider-aws | Go | [[Enhancement]: aws_redshiftserverless_namespace - manageAdminPassword/redshiftIdcApplicationArn](https://github.com/hashicorp/terraform-provider-aws/issues/35135) | 4 | 2024-01-04 | 2026-11-29 |
| hashicorp/terraform-provider-aws | Go | [[Docs]: Add support for package version overrides on aws_amplify_app resource](https://github.com/hashicorp/terraform-provider-aws/issues/27768) | 4 | 2022-11-11 | 2025-12-25 |
| hashicorp/terraform-provider-aws | Go | [AWS network firewall: Ability to attach a firewall policy to a firewall within the same resource](https://github.com/hashicorp/terraform-provider-aws/issues/25352) | 4 | 2022-06-15 | 2026-01-02 |
| hashicorp/consul | Go | [[DevOps] `metrics-checker` GitHub Action Update](https://github.com/hashicorp/consul/issues/12515) | 4 | 2022-03-03 | 2022-06-09 |
| hashicorp/terraform-provider-kubernetes | Go | [kubernetes_role_binding does not support various apigroups](https://github.com/hashicorp/terraform-provider-kubernetes/issues/903) | 4 | 2020-07-08 | 2022-03-04 |
| mattermost/mattermost-plugin-nps | Go | [Fix for: EnablePermalinkPreviews kills nps plugin](https://github.com/mattermost/mattermost-plugin-nps/issues/85) | 4 | 2021-10-08 | 2021-11-08 |
| mattermost/mattermost-plugin-jira | Go | [Jira's autolink should support issue links that contain a comment link in the URL](https://github.com/mattermost/mattermost-plugin-jira/issues/773) | 4 | 2021-06-21 | 2024-09-18 |
| mattermost/mattermost-plugin-github | Go | [Validate syntax when a subscription has an invalid label](https://github.com/mattermost/mattermost-plugin-github/issues/385) | 4 | 2020-10-07 | 2024-09-24 |
| mattermost/mattermost-plugin-github | Go | [Select types of events to subscribe to in a dialog box](https://github.com/mattermost/mattermost-plugin-github/issues/381) | 4 | 2020-10-03 | 2026-02-17 |
| kubernetes/kube-openapi | Go | [Having the same type embedded more than once breaks generation](https://github.com/kubernetes/kube-openapi/issues/129) | 5 | 2019-01-04 | 2024-11-18 |
| microsoft/ethr | Go | [Add UDP based latency testing.](https://github.com/microsoft/ethr/issues/21) | 5 | 2018-12-07 | 2019-01-18 |
| hashicorp/terraform-provider-aws | Go | [aws_storagegateway_smb_file_share: cache_stale_timeout_in_seconds validation rejects 0, but the AWS API accepts it (blocks disabling cache refresh)](https://github.com/hashicorp/terraform-provider-aws/issues/48876) | 5 | 2026-07-09 | 2026-10-15 |
| hashicorp/terraform-provider-aws | Go | [AWS IVS Real Time Stage Terraform Module](https://github.com/hashicorp/terraform-provider-aws/issues/42644) | 5 | 2025-05-16 | 2026-11-29 |
| hashicorp/terraform-provider-aws | Go | [[Enhancement]: aws_dms_endpoint add additional redshift_settings parameters](https://github.com/hashicorp/terraform-provider-aws/issues/38814) | 5 | 2024-08-10 | 2026-06-11 |
| hashicorp/terraform-provider-aws | Go | [[Docs]: Import existing trail using ARN doesn't work, but it does if the trail name is used](https://github.com/hashicorp/terraform-provider-aws/issues/37179) | 5 | 2024-04-30 | 2025-04-02 |
| hashicorp/terraform-provider-aws | Go | [aws_redshiftserverless_namespace restore from snapshot](https://github.com/hashicorp/terraform-provider-aws/issues/35138) | 5 | 2024-01-04 | 2025-01-22 |
| hashicorp/terraform-provider-aws | Go | [[Enhancement]: aws_acm_certificate should guide how to import certificates including transparency logging](https://github.com/hashicorp/terraform-provider-aws/issues/35093) | 5 | 2023-12-29 | 2024-12-25 |
| hashicorp/terraform-provider-aws | Go | [[Bug]: Resource aws_s3_bucket_versioning can't be created for s3 outpost bucket](https://github.com/hashicorp/terraform-provider-aws/issues/33119) | 5 | 2023-08-21 | 2024-12-24 |
| hashicorp/terraform-provider-aws | Go | [Improve error message when AMI id was recently deregistered](https://github.com/hashicorp/terraform-provider-aws/issues/26046) | 5 | 2022-07-29 | 2026-11-28 |
| hashicorp/terraform-provider-azurerm | Go | [azurerm_role_assignment - role_definition_id read wrong format for custom role definition defined at tenant level](https://github.com/hashicorp/terraform-provider-azurerm/issues/13993) | 5 | 2021-11-02 | 2024-02-22 |
| mattermost/mattermost-plugin-mscalendar | Go | [Re-implement autorespond feature](https://github.com/mattermost/mattermost-plugin-mscalendar/issues/227) | 5 | 2021-09-13 | 2023-02-21 |
| mattermost/mattermost-plugin-confluence | Go | [Handle React warnings regarding non-DOM properties](https://github.com/mattermost/mattermost-plugin-confluence/issues/46) | 5 | 2020-04-28 | 2021-10-02 |
| microsoft/terraform-provider-azuredevops | Go | [Full unit test suite isn't running on CI](https://github.com/microsoft/terraform-provider-azuredevops/issues/1439) | 6 | 2025-09-29 | 2026-09-20 |
| hashicorp/terraform-provider-aws | Go | [Route53 Resolver Endpoint Hash Function Prevents Multiple IPs per Subnet When IP Address is Auto-Assigned](https://github.com/hashicorp/terraform-provider-aws/issues/43724) | 6 | 2025-08-05 | 2025-08-20 |
| hashicorp/terraform-provider-aws | Go | [[Bug]: Route 53 Resolver rule resource defines bad defaults for target configuration](https://github.com/hashicorp/terraform-provider-aws/issues/41523) | 6 | 2025-02-23 | 2026-10-15 |
| hashicorp/terraform-provider-aws | Go | [aws_iam_openid_connect_provider rejects valid "url"s](https://github.com/hashicorp/terraform-provider-aws/issues/26483) | 6 | 2022-08-25 | 2025-02-27 |
| hashicorp/consul | Go | [Allow more parameters in topology view `dashboard_url_templates.service`](https://github.com/hashicorp/consul/issues/12401) | 6 | 2022-02-20 | 2026-07-11 |
| hashicorp/waypoint | Go | [Support more than one service_port for Docker](https://github.com/hashicorp/waypoint/issues/1390) | 6 | 2021-04-27 | 2021-06-23 |
| hashicorp/terraform-provider-azurerm | Go | [r/cosmosdb_table: expose connection strings](https://github.com/hashicorp/terraform-provider-azurerm/issues/9990) | 6 | 2020-12-23 | 2026-09-24 |
| mattermost/mattermost-plugin-jira | Go | [When an issue's assignee changes, the plugin should use the connected user's MM handle in the resulting post](https://github.com/mattermost/mattermost-plugin-jira/issues/943) | 6 | 2023-05-16 | 2024-12-19 |
| mattermost/mattermost-plugin-starter-template | Go | [Include stubs for all hooks to get going quickly](https://github.com/mattermost/mattermost-plugin-starter-template/issues/110) | 6 | 2020-07-29 | 2021-10-02 |
| microsoft/ethr | Go | [Support for HTTP requests/s](https://github.com/microsoft/ethr/issues/57) | 7 | 2018-12-28 | 2019-06-19 |
| hashicorp/terraform-provider-aws | Go | [[Enhancement]: `aws_cloudwatch_metric_alarm`: Add validation to prevent specifying both `metric` and `expression`](https://github.com/hashicorp/terraform-provider-aws/issues/41680) | 7 | 2025-03-05 | 2026-10-15 |
| hashicorp/terraform-provider-aws | Go | [[Enhancement]: aws_athena_prepared_statement: Allow multiline (EOT) query strings to preserve comments and line breaks without update-in-place](https://github.com/hashicorp/terraform-provider-aws/issues/41469) | 7 | 2025-02-19 | 2026-09-30 |
| hashicorp/terraform-provider-aws | Go | [[Bug]: aws_kinesis_firehose_delivery_stream continually applies cloudwatch_logging_options](https://github.com/hashicorp/terraform-provider-aws/issues/40446) | 7 | 2024-12-04 | 2026-04-03 |
| hashicorp/vault-csi-provider | Go | [feat: Enable json logging format](https://github.com/hashicorp/vault-csi-provider/issues/177) | 7 | 2022-09-01 | 2026-09-18 |
| hashicorp/consul | Go | [Supporting syntax highlighting for TOML-formatted values when viewing KV in the Consul GUI](https://github.com/hashicorp/consul/issues/12668) | 7 | 2022-03-31 | 2025-12-19 |
| hashicorp/terraform-provider-azurerm | Go | [Support for Recovery Services Vault notification preferences](https://github.com/hashicorp/terraform-provider-azurerm/issues/5423) | 7 | 2020-01-16 | 2022-05-12 |
| hashicorp/terraform-provider-vault | Go | [vault_kubernetes_auth_backend_role: keeps updating in-place (ttl?)](https://github.com/hashicorp/terraform-provider-vault/issues/498) | 7 | 2019-08-12 | 2023-03-14 |
| mattermost/mattermost-plugin-github | Go | [In RHS, display whether there are linked pull requests to issues, and if there are linked issues for pull requests](https://github.com/mattermost/mattermost-plugin-github/issues/271) | 7 | 2020-05-14 | 2023-02-21 |
| hashicorp/terraform-provider-aws | Go | [Error: Unsupported argument: blue_green_update](https://github.com/hashicorp/terraform-provider-aws/issues/44488) | 8 | 2025-09-29 | 2026-10-15 |
| hashicorp/terraform-provider-aws | Go | [`aws_elasticache_serverless_cache` Security Group Ids are incorrectly optional.](https://github.com/hashicorp/terraform-provider-aws/issues/43027) | 8 | 2025-06-16 | 2026-07-16 |
| hashicorp/vault-k8s | Go | [Configurable default log_level and log_format for injected Vault Agent containers](https://github.com/hashicorp/vault-k8s/issues/417) | 8 | 2023-01-28 | 2025-08-28 |
| hashicorp/terraform-provider-aws | Go | [Add CodeArtifact Package Origin Controls](https://github.com/hashicorp/terraform-provider-aws/issues/26623) | 8 | 2022-09-02 | 2026-09-01 |
| hashicorp/terraform-provider-azurerm | Go | [Support azurerm_eventhub_authorization_rule from a single eventhub on azurerm_monitor_diagnostic_setting](https://github.com/hashicorp/terraform-provider-azurerm/issues/14394) | 8 | 2021-11-30 | 2026-08-31 |
| hashicorp/terraform-provider-azurerm | Go | [azurerm_api_management_api_schema doesn't work with JSON schemas](https://github.com/hashicorp/terraform-provider-azurerm/issues/10066) | 8 | 2021-01-06 | 2025-05-23 |
| hashicorp/waypoint | Go | [Improve error message if docker desktop is not running](https://github.com/hashicorp/waypoint/issues/3471) | 10 | 2022-06-18 | 2023-01-06 |
| hashicorp/terraform-provider-aws | Go | [Route53 doesn't validate TXT record lengths](https://github.com/hashicorp/terraform-provider-aws/issues/14941) | 11 | 2020-09-01 | 2025-11-14 |
| hashicorp/terraform-provider-aws | Go | [Timeout for every account destroy with `close_on_deletion`](https://github.com/hashicorp/terraform-provider-aws/issues/46284) | 13 | 2026-02-03 | 2026-08-04 |
| hashicorp/terraform-provider-azurerm | Go | [azurerm_kusto_script failing to create, then saying it already exists on rerun](https://github.com/hashicorp/terraform-provider-azurerm/issues/15649) | 13 | 2022-03-01 | 2025-07-17 |
| hashicorp/terraform-provider-helm | Go | [the provider continues to reveal sensitive variables during destroy or update in-place](https://github.com/hashicorp/terraform-provider-helm/issues/1287) | 14 | 2023-11-09 | 2025-12-02 |
| hashicorp/terraform-provider-aws | Go | [[Enhancement]: Support updateToLatestImageVersion in aws_batch_compute_environment.compute_resources](https://github.com/hashicorp/terraform-provider-aws/issues/39978) | 15 | 2024-10-31 | 2025-01-09 |
| kubernetes/minikube | Go | [Minikube tunnel is not working on Windows (endessly trying to add a route)](https://github.com/kubernetes/minikube/issues/11645) | 17 | 2021-06-13 | 2026-11-29 |
| microsoft/bedrock | HCL | [Dashboard should capture ring name from bedrock.yaml](https://github.com/microsoft/bedrock/issues/1396) | 0 | 2020-04-28 | 2020-05-06 |
| microsoft/bedrock | HCL | [Bedrock repo needs Markdown linting to check for broken links](https://github.com/microsoft/bedrock/issues/1351) | 0 | 2020-04-15 | 2020-04-15 |
| microsoft/bedrock | HCL | [Investigate non-SSH methods on connecting with Flux](https://github.com/microsoft/bedrock/issues/963) | 0 | 2020-02-07 | 2020-03-11 |
| hashicorp/terraform-azurerm-consul | HCL | [vars.tf files should be called variables.tf to conform to module registry convention](https://github.com/hashicorp/terraform-azurerm-consul/issues/12) | 0 | 2018-02-04 | 2018-03-14 |
| microsoft/edge-ai | HCL | [docs(testing): add regression test tracking policy](https://github.com/microsoft/edge-ai/issues/176) | 1 | 2026-02-08 | 2026-06-19 |
| microsoft/edge-ai | HCL | [chore(rust): standardize strip = true across all Rust crates](https://github.com/microsoft/edge-ai/issues/177) | 2 | 2026-02-08 | 2026-04-10 |
| microsoft/edge-ai | HCL | [docs(testing): update testing-validation.md to reflect actual test frameworks](https://github.com/microsoft/edge-ai/issues/144) | 3 | 2026-02-07 | 2026-09-01 |
| microsoft/edge-ai | HCL | [docs(changelog): add CHANGELOG.md generation](https://github.com/microsoft/edge-ai/issues/143) | 3 | 2026-02-07 | 2026-07-30 |
| microsoft/bedrock | HCL | [Option to disable verbose logging in SPK](https://github.com/microsoft/bedrock/issues/758) | 3 | 2019-11-08 | 2020-03-11 |
| kubernetes/k8s.io | HCL | [[Umbrella Issue] Migrate CNCF Ecosystem projects from k8s.gcr.io to registry.k8s.io](https://github.com/kubernetes/k8s.io/issues/4780) | 37 | 2023-02-16 | 2025-12-26 |
| microsoft/flamegrill | HTML | [Network Errors should not hang](https://github.com/microsoft/flamegrill/issues/13) | 0 | 2019-10-04 | 2019-10-11 |
| microsoft/flamegrill | HTML | [CLI: Make Name argument optional](https://github.com/microsoft/flamegrill/issues/9) | 0 | 2019-09-25 | 2019-09-25 |
| microsoft/DevCookbook | HTML | [List collection in the parser omits sublists](https://github.com/microsoft/DevCookbook/issues/4) | 1 | 2020-12-13 | 2021-02-21 |
| cncf/tag-contributor-strategy | HTML | [Charter link is 404](https://github.com/cncf/tag-contributor-strategy/issues/762) | 1 | 2025-02-03 | 2025-09-25 |
| microsoft/DevCookbook | HTML | [Directions subsections cannot be parsed](https://github.com/microsoft/DevCookbook/issues/7) | 2 | 2021-02-21 | 2021-02-21 |
| cncf/tag-app-delivery | HTML | [Automation of tag-app-delivery repo](https://github.com/cncf/tag-app-delivery/issues/566) | 3 | 2024-02-27 | 2024-06-22 |
| cncf/tag-security | HTML | [[Suggestion] Working Group Landing Page](https://github.com/cncf/tag-security/issues/1354) | 4 | 2024-08-23 | 2025-07-19 |
| cncf/tag-observability | HTML | [WG: Create GitHub Pages site for TAG Observability](https://github.com/cncf/tag-observability/issues/39) | 7 | 2021-05-12 | 2023-11-21 |
| microsoft/lst-bench | Java | [Populate TPC-DS tables in CI with data generated at a tiny scale factor](https://github.com/microsoft/lst-bench/issues/182) | 0 | 2023-11-07 | 2023-11-07 |
| microsoft/lst-bench | Java | [New CDC with transactional consistency guarantees scenario](https://github.com/microsoft/lst-bench/issues/157) | 0 | 2023-10-19 | 2023-10-19 |
| microsoft/lst-bench | Java | [New data cleaning scenario](https://github.com/microsoft/lst-bench/issues/156) | 0 | 2023-10-19 | 2023-10-19 |
| microsoft/lst-bench | Java | [Create a new test with multiple experiment repetitions.](https://github.com/microsoft/lst-bench/issues/114) | 0 | 2023-08-24 | 2023-08-24 |
| microsoft/lst-bench | Java | [Update Build Workflow to Trigger Python Tests for new PRs](https://github.com/microsoft/lst-bench/issues/92) | 0 | 2023-06-28 | 2023-06-28 |
| microsoft/lst-bench | Java | [Dump experiment parameter values in telemetry payload](https://github.com/microsoft/lst-bench/issues/9) | 0 | 2023-05-02 | 2023-05-02 |
| microsoft/XStudio | Java | [Could Hydra Lab add an icon aside the private device/agent?](https://github.com/microsoft/XStudio/issues/345) | 0 | 2023-03-08 | 2023-07-10 |
| microsoft/entref-spring-boot | Java | [Require AAD and API env variables to be set on production build of UI](https://github.com/microsoft/entref-spring-boot/issues/26) | 0 | 2018-12-11 | 2019-01-02 |
| microsoft/build-server-for-gradle | Java | [Consider using the TestKit to do cross version tests](https://github.com/microsoft/build-server-for-gradle/issues/151) | 1 | 2024-06-12 | 2025-11-18 |
| microsoft/build-server-for-gradle | Java | [Remove getSourceCompatibility() and getTargetCompatibility()](https://github.com/microsoft/build-server-for-gradle/issues/112) | 1 | 2023-12-05 | 2025-11-18 |
| microsoft/build-server-for-gradle | Java | [Use URIBuilder to add query paramaters.](https://github.com/microsoft/build-server-for-gradle/issues/52) | 1 | 2023-07-21 | 2026-07-28 |
| microsoft/lst-bench | Java | [Make telemetry capture/writing thread-safe.](https://github.com/microsoft/lst-bench/issues/28) | 1 | 2023-05-16 | 2023-05-17 |
| microsoft/copilot-for-eclipse | Java | [The Copilot Chat view retains file context even after the file is closed](https://github.com/microsoft/copilot-for-eclipse/issues/277) | 2 | 2026-06-05 | 2026-12-02 |
| microsoft/typespec | Java | [testing: expectDiagnostics() should provide an option to ignore ordering](https://github.com/microsoft/typespec/issues/5818) | 4 | 2025-01-30 | 2026-11-20 |
| microsoft/typespec | Java | [JetBrains IDEs Plugin](https://github.com/microsoft/typespec/issues/3304) | 4 | 2024-05-08 | 2025-04-15 |
| microsoft/gctoolkit | Java | [Remove if("Finished") when we start collecting this information](https://github.com/microsoft/gctoolkit/issues/152) | 9 | 2021-10-25 | 2026-02-26 |
| microsoft/copilot-for-eclipse | Java | [Unable to use the Java source file corresponding to the class file as context](https://github.com/microsoft/copilot-for-eclipse/issues/117) | 13 | 2026-04-15 | 2026-06-25 |
| layer5io/layer5 | JavaScript | [[UI/UX] Update outdated Docker branding assets across Layer5 website](https://github.com/layer5io/layer5/issues/8630) | 1 | 2026-12-03 | 2026-12-03 |
| hashicorp/vault-action | JavaScript | [[BUG] JWT method adds kubernetesTokenPath when using Kubernetes-hosted runner](https://github.com/hashicorp/vault-action/issues/244) | 1 | 2021-08-20 | 2021-10-08 |
| huggingface/transformers.js | JavaScript | [Is 'aggregation_strategy' parameter available for token classification pipeline?](https://github.com/huggingface/transformers.js/issues/633) | 2 | 2024-03-07 | 2024-06-09 |
| huggingface/transformers.js | JavaScript | [[Feature request] Return offset mapping using tokenizer](https://github.com/huggingface/transformers.js/issues/425) | 2 | 2023-11-30 | 2024-01-12 |
| microsoft/react-native-windows-samples | JavaScript | [Codegen Does Not Generate Files for .tsx File Type](https://github.com/microsoft/react-native-windows-samples/issues/976) | 2 | 2024-09-23 | 2025-03-28 |
| microsoft/react-native-windows-samples | JavaScript | [Document node 18 dependecies](https://github.com/microsoft/react-native-windows-samples/issues/861) | 2 | 2023-07-14 | 2026-06-18 |
| EddieHubCommunity/RepoRater | JavaScript | [[BUG] Update the preview in the readme](https://github.com/EddieHubCommunity/RepoRater/issues/152) | 2 | 2024-08-02 | 2024-09-03 |
| microsoft/react-native-windows-samples | JavaScript | [Glyph documentation should describe packaging font file/fontUri requirement](https://github.com/microsoft/react-native-windows-samples/issues/286) | 3 | 2020-10-01 | 2021-09-16 |
| hashicorp/vault-action | JavaScript | [Support retreiving specific version of a secret from the K/V engine](https://github.com/hashicorp/vault-action/issues/13) | 3 | 2020-02-04 | 2025-07-31 |
| freeCodeCamp/100DaysOfCode-twitter-bot | JavaScript | [Contributing needs work](https://github.com/freeCodeCamp/100DaysOfCode-twitter-bot/issues/112) | 4 | 2017-12-02 | 2018-03-24 |
| freeCodeCamp/100DaysOfCode-twitter-bot | JavaScript | [Welcome bot! Respond to the user when committing to 100DaysOfCode](https://github.com/freeCodeCamp/100DaysOfCode-twitter-bot/issues/96) | 5 | 2017-10-03 | 2026-04-28 |
| layer5io/docs | JavaScript | [Convert Images into Meshery Design.](https://github.com/layer5io/docs/issues/646) | 6 | 2025-07-10 | 2025-12-25 |
| layer5io/docs | JavaScript | [Screen capture includes Grammarly](https://github.com/layer5io/docs/issues/543) | 7 | 2025-05-06 | 2026-11-18 |
| layer5io/layer5 | JavaScript | [[Screenshots] Chaos Mesh under 'How it Works See It in Action' section](https://github.com/layer5io/layer5/issues/4867) | 7 | 2023-09-07 | 2026-03-22 |
| decentraland/land | JavaScript | [docs needed](https://github.com/decentraland/land/issues/154) | 8 | 2021-04-29 | 2021-04-30 |
| huggingface/transformers.js | JavaScript | [[Doc request] Add an example guide of how to use it in Svelte (and deploy to HF Spaces)](https://github.com/huggingface/transformers.js/issues/171) | 9 | 2023-06-29 | 2026-11-09 |
| freeCodeCamp/100DaysOfCode-twitter-bot | JavaScript | [Update docs to the KCD README pattern](https://github.com/freeCodeCamp/100DaysOfCode-twitter-bot/issues/131) | 9 | 2018-03-25 | 2022-08-18 |
| layer5io/layer5 | JavaScript | [[Screenshots] Flagger under 'How it Works See It in Action' section](https://github.com/layer5io/layer5/issues/5331) | 10 | 2024-01-23 | 2026-10-16 |
| layer5io/layer5 | JavaScript | [[Screenshots] Containerssh under 'How it Works See It in Action' section](https://github.com/layer5io/layer5/issues/4876) | 10 | 2023-09-07 | 2026-03-22 |
| layer5io/layer5 | JavaScript | [Enhance or replace the "Star the Repo" button](https://github.com/layer5io/layer5/issues/7859) | 11 | 2026-07-10 | 2026-11-30 |
| layer5io/layer5 | JavaScript | [[Screenshots] Cert Manager Crds under 'How it Works See It in Action' section](https://github.com/layer5io/layer5/issues/4865) | 12 | 2023-09-07 | 2026-12-03 |
| mattermost/mattermost-plugin-gitlab | JavaScript | [Support config variable to disable project access check for incoming webhook event](https://github.com/mattermost/mattermost-plugin-gitlab/issues/463) | 13 | 2024-02-17 | 2024-08-23 |
| layer5io/layer5 | JavaScript | [[Screenshots] Cloudevents under 'How it Works See It in Action' section](https://github.com/layer5io/layer5/issues/4869) | 15 | 2023-09-07 | 2026-11-28 |
| layer5io/layer5 | JavaScript | [[Visual Design] New Recognition Badge: Event Evangelist Badge](https://github.com/layer5io/layer5/issues/4809) | 17 | 2023-08-31 | 2026-04-25 |
| layer5io/layer5 | JavaScript | [[Screenshots] Cilium under 'How it Works See It in Action' section](https://github.com/layer5io/layer5/issues/4868) | 18 | 2023-09-07 | 2026-09-11 |
| layer5io/layer5-academy | JavaScript | [[Docs] Convert meshery design image to embedded meshery design](https://github.com/layer5io/layer5-academy/issues/32) | 21 | 2025-07-25 | 2026-11-20 |
| layer5io/layer5 | JavaScript | [[SEO] First Contentful Paint (FCP): gatsby-plugin-webpack-bundle-analyser-v2](https://github.com/layer5io/layer5/issues/6449) | 21 | 2025-05-15 | 2026-11-26 |
| layer5io/layer5 | JavaScript | [[Screenshots] Devstream under 'How it Works See It in Action' section](https://github.com/layer5io/layer5/issues/4887) | 33 | 2023-09-07 | 2026-12-03 |
| layer5io/layer5 | JavaScript | [[UX] Visual Design needed for incorporation of Writing Program into Internship Programs page](https://github.com/layer5io/layer5/issues/4918) | 39 | 2023-09-15 | 2026-05-15 |
| cncf/landscape-graph | Jupyter Notebook | [Create full-text indices (Lucene) for relationships' properties](https://github.com/cncf/landscape-graph/issues/20) | 0 | 2022-04-17 | 2022-04-21 |
| microsoft/lida | Jupyter Notebook | [Dockerfile and docker-compose](https://github.com/microsoft/lida/issues/26) | 1 | 2023-08-30 | 2023-11-17 |
| microsoft/FLAML | Jupyter Notebook | [Add an announcement of the discord channel](https://github.com/microsoft/FLAML/issues/764) | 1 | 2022-10-13 | 2022-11-17 |
| microsoft/FLAML | Jupyter Notebook | [samples about conversion to ONNX](https://github.com/microsoft/FLAML/issues/429) | 1 | 2022-01-25 | 2023-09-26 |
| microsoft/Quantum | Jupyter Notebook | [State visualizer sample readme is outdated](https://github.com/microsoft/Quantum/issues/426) | 1 | 2020-09-17 | 2020-12-21 |
| cncf/landscape-graph | Jupyter Notebook | [Spike: Visualization Tools & Libraries](https://github.com/cncf/landscape-graph/issues/72) | 1 | 2022-04-30 | 2023-09-29 |
| cncf/landscape-graph | Jupyter Notebook | [Create gource visualizations for all cncf project related repos](https://github.com/cncf/landscape-graph/issues/21) | 1 | 2022-04-17 | 2023-01-28 |
| microsoft/FLAML | Jupyter Notebook | [Documentation about small budget](https://github.com/microsoft/FLAML/issues/748) | 2 | 2022-10-04 | 2023-02-06 |
| microsoft/FLAML | Jupyter Notebook | [New HCrystalBall release](https://github.com/microsoft/FLAML/issues/509) | 2 | 2022-04-01 | 2022-04-01 |
| microsoft/Quantum | Jupyter Notebook | ["Intro to QSharp" samples](https://github.com/microsoft/Quantum/issues/422) | 2 | 2020-09-01 | 2022-09-29 |
| microsoft/tensorwatch | Jupyter Notebook | [How to use Watcher / WatcherClient over tcp/ip network? (ex. cloud - local)](https://github.com/microsoft/tensorwatch/issues/30) | 2 | 2019-07-03 | 2019-07-18 |
| cncf/landscape-graph | Jupyter Notebook | [Automatically generate GH Issue Labels for all Sub-Graph Modules](https://github.com/cncf/landscape-graph/issues/84) | 2 | 2022-07-15 | 2026-01-14 |
| cncf/landscape-graph | Jupyter Notebook | [Docs: list jetbrains graph db plugin in dev setup](https://github.com/cncf/landscape-graph/issues/82) | 2 | 2022-05-08 | 2026-08-22 |
| cncf/landscape-graph | Jupyter Notebook | [create apps/landscape-introspector (introspector docs, example)](https://github.com/cncf/landscape-graph/issues/51) | 2 | 2022-04-26 | 2026-10-01 |
| microsoft/lida | Jupyter Notebook | [Dataset Finder (Data Discovery Tool)](https://github.com/microsoft/lida/issues/10) | 3 | 2023-08-21 | 2023-09-08 |
| microsoft/FLAML | Jupyter Notebook | [use_label_encoder warning with xgboost](https://github.com/microsoft/FLAML/issues/1120) | 3 | 2023-07-11 | 2023-07-12 |
| microsoft/FLAML | Jupyter Notebook | [support anomaly detection](https://github.com/microsoft/FLAML/issues/413) | 4 | 2022-01-19 | 2026-07-01 |
| microsoft/FLAML | Jupyter Notebook | [how to pass categorical features names or indices to learner](https://github.com/microsoft/FLAML/issues/805) | 5 | 2022-11-08 | 2023-11-16 |
| microsoft/QuantumKatas | Jupyter Notebook | [Fix math mode rendering in browser](https://github.com/microsoft/QuantumKatas/issues/809) | 5 | 2022-07-28 | 2022-08-05 |
| cncf/landscape-graph | Jupyter Notebook | [Implement autogenerated mocks for GraphQL API from schema](https://github.com/cncf/landscape-graph/issues/103) | 5 | 2022-09-03 | 2026-10-01 |
| microsoft/QuantumKatas | Jupyter Notebook | [Improve error messaging for the katas that allow it](https://github.com/microsoft/QuantumKatas/issues/176) | 7 | 2019-10-01 | 2020-10-05 |
| cncf/landscape-graph | Jupyter Notebook | [Create documentation site (GitHub Pages or Netlify) using Docusaurus](https://github.com/cncf/landscape-graph/issues/97) | 7 | 2022-08-20 | 2025-01-23 |
| microsoft/lida | Jupyter Notebook | [Evaluation of HF Models with LIDA](https://github.com/microsoft/lida/issues/41) | 9 | 2023-09-18 | 2024-03-19 |
| huggingface/huggingface-gemma-recipes | Jupyter Notebook | [📣 Call for contributions!](https://github.com/huggingface/huggingface-gemma-recipes/issues/4) | 11 | 2025-06-30 | 2025-10-20 |
| microsoft/Quantum | Jupyter Notebook | [Some READMEs are outdated (new samples missing)](https://github.com/microsoft/Quantum/issues/432) | 11 | 2020-09-24 | 2021-09-28 |
| microsoft/FLAML | Jupyter Notebook | [Flaml/LightGBM - Shouldn't I found better/faster or equal results from FLAML than direct LightGBM?](https://github.com/microsoft/FLAML/issues/785) | 12 | 2022-10-31 | 2023-01-16 |
| huggingface/huggingface-llama-recipes | Jupyter Notebook | [Call for contributions](https://github.com/huggingface/huggingface-llama-recipes/issues/43) | 20 | 2024-09-30 | 2025-01-30 |
| microsoft/surface-duo-sdk-samples-kotlin | Kotlin | [[Picture-in-Picture] Create new sample that highlights this feature](https://github.com/microsoft/surface-duo-sdk-samples-kotlin/issues/55) | 2 | 2021-10-12 | 2023-01-13 |
| microsoft/surface-duo-sdk-samples-kotlin | Kotlin | [[Hinge-angle] Update Hinge-sensor sample to new hinge sensor type from Android 11](https://github.com/microsoft/surface-duo-sdk-samples-kotlin/issues/54) | 4 | 2021-10-12 | 2023-01-13 |
| huggingface/agents-course | MDX | [Improve diagrams in unit 2.1](https://github.com/huggingface/agents-course/issues/233) | 6 | 2025-02-25 | 2026-05-03 |
| layer5io/exoscale-academy | Makefile | [Convert Images into Meshery Design [ Kubernetes Workshop]](https://github.com/layer5io/exoscale-academy/issues/45) | 4 | 2025-07-18 | 2026-04-10 |
| layer5io/exoscale-academy | Makefile | [Kubernetes Workshop Image-8](https://github.com/layer5io/exoscale-academy/issues/53) | 10 | 2025-07-18 | 2026-12-01 |
| huggingface/awesome-huggingface | Other | [[hacktoberfest] Hugging Face Collections Hacktoberfest challenge](https://github.com/huggingface/awesome-huggingface/issues/28) | 0 | 2023-10-11 | 2023-10-11 |
| microsoft/adfsLogTools | Other | [Do farm behavior level validation before allowing "*" for -Server](https://github.com/microsoft/adfsLogTools/issues/13) | 0 | 2018-02-10 | 2018-02-10 |
| decentraland/dapps-issues | Other | [[Events] Update the Share link to use the new `jump-in` site.](https://github.com/decentraland/dapps-issues/issues/247) | 0 | 2025-07-03 | 2025-07-03 |
| decentraland/dapps-issues | Other | [Add a banner to communicate possible downtimes of our/thirdparty services](https://github.com/decentraland/dapps-issues/issues/20) | 0 | 2022-03-11 | 2022-03-11 |
| microsoft/vscode-docs-authoring | Other | [function to auto-generate a list of H3 links under an H2](https://github.com/microsoft/vscode-docs-authoring/issues/690) | 1 | 2020-07-20 | 2020-09-28 |
| decentraland/sdk | Other | [Remove the mandatory `?v=` from the renderer fetch](https://github.com/decentraland/sdk/issues/201) | 1 | 2022-02-21 | 2022-12-22 |
| microsoft/vscode-docs-authoring | Other | [Can we have few documentation changes to include default shortcuts for Mac OS as well?](https://github.com/microsoft/vscode-docs-authoring/issues/710) | 2 | 2020-08-05 | 2026-11-04 |
| hashicorp/waypoint-examples | PHP | [Add extra documentation to help users get started with Kubernetes examples](https://github.com/hashicorp/waypoint-examples/issues/68) | 0 | 2021-06-02 | 2022-02-09 |
| godotengine/godot-asset-library | PHP | [Categories need a description (tooltip?) when hovered/selected](https://github.com/godotengine/godot-asset-library/issues/74) | 1 | 2016-09-28 | 2020-03-09 |
| godotengine/godot-asset-library | PHP | [keep the content of the submition form when its not validated, or try some ajax realtime pre-validation](https://github.com/godotengine/godot-asset-library/issues/61) | 1 | 2016-09-04 | 2016-09-08 |
| hashicorp/waypoint-examples | PHP | [Add a Rails example with db migration and rollback](https://github.com/hashicorp/waypoint-examples/issues/52) | 1 | 2021-01-05 | 2021-09-14 |
| hashicorp/waypoint-examples | PHP | [Add a Django example](https://github.com/hashicorp/waypoint-examples/issues/51) | 1 | 2021-01-05 | 2021-09-14 |
| godotengine/godot-asset-library | PHP | [A way to cancel edit requests](https://github.com/godotengine/godot-asset-library/issues/149) | 3 | 2018-06-27 | 2020-05-07 |
| hashicorp/waypoint-examples | PHP | [Add Elixir Phoenix example](https://github.com/hashicorp/waypoint-examples/issues/34) | 4 | 2020-10-15 | 2022-02-14 |
| godotengine/godot-asset-library | PHP | [Sanitize inputs for Asset data/fields, like URLs](https://github.com/godotengine/godot-asset-library/issues/204) | 5 | 2020-03-08 | 2021-11-03 |
| microsoft/containers-toolkit | PowerShell | [Install commands uninstall and reinstall the tool even it exists](https://github.com/microsoft/containers-toolkit/issues/20) | 0 | 2024-05-29 | 2025-01-30 |
| microsoft/CSS-Exchange | PowerShell | [TLS / EP settings script](https://github.com/microsoft/CSS-Exchange/issues/2034) | 0 | 2024-03-08 | 2024-12-10 |
| microsoft/CSS-Exchange | PowerShell | [[Work Item] VSSTester Script updates](https://github.com/microsoft/CSS-Exchange/issues/1961) | 0 | 2024-01-29 | 2025-01-07 |
| microsoft/CSS-Exchange | PowerShell | [[Work Item] Create a Shared Function(s) for displaying object in a common format to avoid lots of lines of code/code changes](https://github.com/microsoft/CSS-Exchange/issues/1773) | 0 | 2023-07-21 | 2024-04-17 |
| microsoft/CSS-Exchange | PowerShell | [[Work Item] Add Script for Checking Time Zone Settings against a computer.](https://github.com/microsoft/CSS-Exchange/issues/1672) | 0 | 2023-04-19 | 2024-12-10 |
| microsoft/PowerShellForGitHub | PowerShell | [Code of Conduct API preview is being deprecated](https://github.com/microsoft/PowerShellForGitHub/issues/343) | 0 | 2021-10-07 | 2021-10-07 |
| microsoft/PowerShellForGitHub | PowerShell | [Update New-GitHubRepositoryBranchProtectionRule parameters to match those of New-GitHubRepositoryBranchPatternProtectionRule](https://github.com/microsoft/PowerShellForGitHub/issues/320) | 0 | 2021-03-23 | 2021-05-10 |
| microsoft/PSRule.Rules.Kubernetes | PowerShell | [Add helm chart validation example](https://github.com/microsoft/PSRule.Rules.Kubernetes/issues/48) | 0 | 2020-05-01 | 2020-05-01 |
| microsoft/AzureAutomation-Account-Modules-Update | PowerShell | [404 Error when updating "AzureRM.Subscription  0.2.1-preview" module](https://github.com/microsoft/AzureAutomation-Account-Modules-Update/issues/12) | 0 | 2019-06-11 | 2019-06-13 |
| microsoft/AzureAutomation-Account-Modules-Update | PowerShell | [Fails/ Loops if Run As Account is broken/ not sufficient permissions](https://github.com/microsoft/AzureAutomation-Account-Modules-Update/issues/3) | 0 | 2019-02-20 | 2019-05-04 |
| microsoft/adfsToolbox | PowerShell | [Do farm behavior level validation before allowing "*" for -Server](https://github.com/microsoft/adfsToolbox/issues/31) | 0 | 2018-08-15 | 2018-08-15 |
| microsoft/CSS-Exchange | PowerShell | [[Work Item] Check TLS settings against any computer](https://github.com/microsoft/CSS-Exchange/issues/1738) | 1 | 2023-06-12 | 2026-08-07 |
| microsoft/Requirements | PowerShell | [Replace `Import-Module` and `.` with `using module`](https://github.com/microsoft/Requirements/issues/55) | 1 | 2019-11-27 | 2020-02-10 |
| microsoft/Requirements | PowerShell | [Configure PSScriptAnalyzerSettings to use consistent indentation](https://github.com/microsoft/Requirements/issues/39) | 1 | 2019-09-21 | 2019-09-25 |
| microsoft/hve-core | PowerShell | [docs: Update stale documentation - docs/planning/brds/sssc-planner-security-brd.md](https://github.com/microsoft/hve-core/issues/2912) | 2 | 2026-09-14 | 2026-11-07 |
| microsoft/Requirements | PowerShell | [Integration tests](https://github.com/microsoft/Requirements/issues/22) | 2 | 2019-07-09 | 2019-09-25 |
| microsoft/unitysetup.powershell | PowerShell | [Installs should set path environment vars so capabilities can be detected.](https://github.com/microsoft/unitysetup.powershell/issues/111) | 2 | 2018-05-21 | 2018-10-08 |
| microsoft/PowerShellForGitHub | PowerShell | [Exported functions not behaving correctly with -ErrorAction SilentlyContinue](https://github.com/microsoft/PowerShellForGitHub/issues/409) | 3 | 2023-06-26 | 2023-07-24 |
| microsoft/VSTSAgent.PowerShell | PowerShell | [Allow passing proxy settings to agent configuration in Install-VSTSAgent](https://github.com/microsoft/VSTSAgent.PowerShell/issues/8) | 3 | 2018-05-11 | 2020-03-17 |
| microsoft/Requirements | PowerShell | [Format-Checklist does not accept parameter input](https://github.com/microsoft/Requirements/issues/29) | 4 | 2019-09-08 | 2019-09-13 |
| microsoft/PowerShellForGitHub | PowerShell | [Update Invoke-GHRestMethodMultipleResult to take a body](https://github.com/microsoft/PowerShellForGitHub/issues/290) | 6 | 2020-09-27 | 2021-05-10 |
| microsoft/PowerShellForGitHub | PowerShell | [Remaining work for API Completeness](https://github.com/microsoft/PowerShellForGitHub/issues/70) | 12 | 2018-12-11 | 2023-04-28 |
| microsoft/teams-agent-accelerator-libs-py | Python | [Expose the ability to add memory explicitly](https://github.com/microsoft/teams-agent-accelerator-libs-py/issues/57) | 0 | 2024-12-16 | 2025-01-06 |
| microsoft/vasim | Python | [Remove hardcodings](https://github.com/microsoft/vasim/issues/7) | 0 | 2024-08-30 | 2024-08-31 |
| microsoft/BitBLAS | Python | [[Feature Request] Support group index option for quant linear](https://github.com/microsoft/BitBLAS/issues/65) | 0 | 2024-07-01 | 2024-07-01 |
| microsoft/hi-ml | Python | [Rename cpath smoke tests](https://github.com/microsoft/hi-ml/issues/719) | 0 | 2023-01-05 | 2023-01-11 |
| microsoft/AzureTRE | Python | [Parameterize disk size for Nexus VM with drop down for options](https://github.com/microsoft/AzureTRE/issues/2968) | 0 | 2022-12-15 | 2023-01-20 |
| microsoft/picologging | Python | [No HTTPHandler class](https://github.com/microsoft/picologging/issues/93) | 0 | 2022-09-24 | 2022-10-10 |
| microsoft/picologging | Python | [No logging.raiseExceptions](https://github.com/microsoft/picologging/issues/83) | 0 | 2022-09-22 | 2022-10-10 |
| microsoft/picologging | Python | [No SysLogHandler class](https://github.com/microsoft/picologging/issues/80) | 0 | 2022-09-22 | 2022-10-10 |
| microsoft/Graphormer | Python | [About Periodic boundary condition invariance](https://github.com/microsoft/Graphormer/issues/137) | 0 | 2022-09-22 | 2022-10-20 |
| microsoft/picologging | Python | [No LoggerAdapter class](https://github.com/microsoft/picologging/issues/79) | 0 | 2022-09-22 | 2022-10-10 |
| microsoft/hi-ml | Python | [Pyright config file in multimodal can be deleted](https://github.com/microsoft/hi-ml/issues/457) | 0 | 2022-06-27 | 2022-07-01 |
| microsoft/picologging | Python | [Cap vector size or decide on a better map type.](https://github.com/microsoft/picologging/issues/3) | 0 | 2022-06-21 | 2022-10-10 |
| microsoft/hi-ml | Python | [health_ml repository_root_directory function is duplicate of git_repo_root_folder](https://github.com/microsoft/hi-ml/issues/338) | 0 | 2022-05-11 | 2023-01-11 |
| microsoft/hi-ml | Python | [Microsoft copyright notice is missing from some files](https://github.com/microsoft/hi-ml/issues/316) | 0 | 2022-04-21 | 2023-01-11 |
| microsoft/hi-ml | Python | [Snippets in README should be (more) self-contained](https://github.com/microsoft/hi-ml/issues/225) | 0 | 2022-03-08 | 2022-05-16 |
| microsoft/AzureTRE | Python | [Validation Missing from API Endpoints](https://github.com/microsoft/AzureTRE/issues/1123) | 0 | 2022-01-13 | 2026-11-28 |
| microsoft/dstoolkit-mlops-base | Python | [Endpoint Model Profiler](https://github.com/microsoft/dstoolkit-mlops-base/issues/32) | 0 | 2021-11-03 | 2021-11-03 |
| microsoft/lightgbm-benchmark | Python | [Implement pre-processing and training on LETOR dataset](https://github.com/microsoft/lightgbm-benchmark/issues/128) | 0 | 2021-10-27 | 2021-11-08 |
| microsoft/quilla | Python | [Add a RunProgram action](https://github.com/microsoft/quilla/issues/48) | 0 | 2021-07-21 | 2021-07-21 |
| microsoft/quilla | Python | [Add support for loading configuration from environment variables](https://github.com/microsoft/quilla/issues/47) | 0 | 2021-07-21 | 2021-07-21 |
| microsoft/quilla | Python | [Add plugin to Quilla for processing YAML inputs](https://github.com/microsoft/quilla/issues/46) | 0 | 2021-07-21 | 2024-10-23 |
| microsoft/quilla | Python | [Discover all files if specified definition file is actually a directory](https://github.com/microsoft/quilla/issues/10) | 0 | 2021-06-29 | 2021-07-22 |
| microsoft/knossos-ksc | Python | [Sexpdata improvements](https://github.com/microsoft/knossos-ksc/issues/451) | 0 | 2020-11-23 | 2021-03-01 |
| microsoft/InnerEye-DeepLearning | Python | [Patch visualization: Highlight that areas that are never sampled](https://github.com/microsoft/InnerEye-DeepLearning/issues/301) | 0 | 2020-10-28 | 2022-05-19 |
| microsoft/hummingbird | Python | [Add more test in test_extra_conf](https://github.com/microsoft/hummingbird/issues/337) | 0 | 2020-10-19 | 2020-10-19 |
| microsoft/knossos-ksc | Python | [Make rules take a vector of variables](https://github.com/microsoft/knossos-ksc/issues/374) | 0 | 2020-09-07 | 2020-09-07 |
| microsoft/hummingbird | Python | [Add notebook example for torchscript example](https://github.com/microsoft/hummingbird/issues/235) | 0 | 2020-08-14 | 2020-08-14 |
| microsoft/pvscbot | Python | [Add the 'type-bug' label to issues with no 'type-*' label](https://github.com/microsoft/pvscbot/issues/56) | 0 | 2020-03-23 | 2020-03-23 |
| microsoft/pvscbot | Python | [Add type hints everywhere](https://github.com/microsoft/pvscbot/issues/52) | 0 | 2020-03-06 | 2020-03-16 |
| microsoft/0xDeCA10B | Python | [[demo] Search the blockchain for models already added but not listed](https://github.com/microsoft/0xDeCA10B/issues/60) | 0 | 2019-12-06 | 2019-12-06 |
| microsoft/0xDeCA10B | Python | [[demo] [add] Allow uploading a vocab](https://github.com/microsoft/0xDeCA10B/issues/59) | 0 | 2019-12-04 | 2020-10-22 |
| microsoft/0xDeCA10B | Python | [[demo] Add ability to remove data from the list of data](https://github.com/microsoft/0xDeCA10B/issues/56) | 0 | 2019-12-03 | 2020-10-22 |
| microsoft/praxxis | Python | [Wording changes for rules addition/deletion](https://github.com/microsoft/praxxis/issues/32) | 0 | 2019-08-01 | 2019-08-01 |
| microsoft/praxxis | Python | [add running notebooks from file path](https://github.com/microsoft/praxxis/issues/14) | 0 | 2019-07-30 | 2019-07-30 |
| microsoft/pvscbot | Python | [Parameterize tests for when not to muck with 'classify' label](https://github.com/microsoft/pvscbot/issues/25) | 0 | 2019-06-26 | 2020-01-15 |
| microsoft/logmerge | Python | [logmerge \| more  plus quitting can yield Broken Pipe exception](https://github.com/microsoft/logmerge/issues/5) | 0 | 2018-12-15 | 2019-10-26 |
| huggingface/nanotron | Python | [Add Debug utility to be able to preview first samples used for training](https://github.com/huggingface/nanotron/issues/184) | 1 | 2024-05-27 | 2025-04-21 |
| huggingface/nanotron | Python | [We don't save checkpoint after training ends](https://github.com/huggingface/nanotron/issues/163) | 1 | 2024-05-06 | 2025-02-18 |
| huggingface/nanotron | Python | [FEAT: Support 1.58-bit LLMs training](https://github.com/huggingface/nanotron/issues/114) | 1 | 2024-03-21 | 2024-04-03 |
| huggingface/dataset-viewer | Python | [Use `revision_exists` (hfh)](https://github.com/huggingface/dataset-viewer/issues/2562) | 1 | 2024-03-08 | 2025-07-01 |
| huggingface/nanotron | Python | [[Feature] Refactor `ParallelContext.world_rank_matrix`](https://github.com/huggingface/nanotron/issues/77) | 1 | 2024-02-19 | 2026-08-25 |
| huggingface/nanotron | Python | [[Feature Request] Add simple communications benchmarks to the repo](https://github.com/huggingface/nanotron/issues/43) | 1 | 2024-01-25 | 2024-01-25 |
| microsoft/mssql-django | Python | [JSON-null key lookups use OPENJSON, which requires database compatibility level 130 (fails on down-leveled 2016-2019 databases)](https://github.com/microsoft/mssql-django/issues/592) | 1 | 2026-09-08 | 2026-09-10 |
| microsoft/mssql-django | Python | [JSONField key isnull=True over-matches JSON null values on SQL Server (also causes wrong iexact=None on Django < 6.1)](https://github.com/microsoft/mssql-django/issues/591) | 1 | 2026-09-08 | 2026-09-08 |
| microsoft/teams-agent-accelerator-libs-py | Python | [Provide cleaner api for building citations for memories](https://github.com/microsoft/teams-agent-accelerator-libs-py/issues/72) | 1 | 2024-12-19 | 2025-11-17 |
| microsoft/hummingbird | Python | [Need to update setup.py description](https://github.com/microsoft/hummingbird/issues/766) | 1 | 2024-03-08 | 2026-12-01 |
| microsoft/restler-fuzzer | Python | ["create_once" causes not 100% coverage for all APIs](https://github.com/microsoft/restler-fuzzer/issues/830) | 1 | 2023-11-03 | 2023-11-04 |
| microsoft/picologging | Python | [Logger doesn't support weak reference](https://github.com/microsoft/picologging/issues/94) | 1 | 2022-09-24 | 2022-10-12 |
| microsoft/hi-ml | Python | [LR scheduler issue with multiple parameter groups](https://github.com/microsoft/hi-ml/issues/611) | 1 | 2022-09-23 | 2022-09-23 |
| microsoft/InnerEye-DeepLearning | Python | [Make updates to avoid lightning deprecation warnings](https://github.com/microsoft/InnerEye-DeepLearning/issues/751) | 1 | 2022-06-22 | 2023-05-21 |
| microsoft/restler-fuzzer | Python | [add headers to examples checker](https://github.com/microsoft/restler-fuzzer/issues/457) | 1 | 2022-02-03 | 2023-10-28 |
| microsoft/qlib | Python | [Upgrading lightGBM API usage](https://github.com/microsoft/qlib/issues/904) | 1 | 2022-01-31 | 2023-03-19 |
| microsoft/AzureTRE | Python | [Add test-coverage to test/lint pipeline](https://github.com/microsoft/AzureTRE/issues/194) | 1 | 2021-06-07 | 2025-06-27 |
| microsoft/praxxis | Python | [add display for deleting parameter](https://github.com/microsoft/praxxis/issues/24) | 1 | 2019-07-31 | 2020-01-04 |
| microsoft/praxxis | Python | [add custom editor support](https://github.com/microsoft/praxxis/issues/16) | 1 | 2019-07-30 | 2020-01-04 |
| huggingface/lighteval | Python | [Call for contributions: Translate lighteval's doc into Chinese](https://github.com/huggingface/lighteval/issues/716) | 2 | 2025-05-14 | 2025-05-19 |
| huggingface/nanotron | Python | [[Feature] Asyncronous Serialization](https://github.com/huggingface/nanotron/issues/87) | 2 | 2024-03-02 | 2025-02-20 |
| huggingface/dataset-viewer | Python | [Use "Sign-In with HF" instead of token in admin-UI](https://github.com/huggingface/dataset-viewer/issues/2373) | 2 | 2024-02-01 | 2025-07-03 |
| huggingface/nanotron | Python | [[Feature Request] Support Data Streaming for faster training of large models](https://github.com/huggingface/nanotron/issues/45) | 2 | 2024-01-26 | 2024-03-03 |
| microsoft/mssql-django | Python | [[Django 6.1] JSONField key iexact=None lookup returns wrong results on SQL Server](https://github.com/microsoft/mssql-django/issues/574) | 2 | 2026-08-07 | 2026-08-11 |
| microsoft/vscode-black-formatter | Python | [black is using cached pyproject.toml instead of the actual one](https://github.com/microsoft/vscode-black-formatter/issues/569) | 2 | 2025-04-18 | 2025-04-28 |
| microsoft/AutoPodcaster | Python | [Add devcontainer](https://github.com/microsoft/AutoPodcaster/issues/9) | 2 | 2025-01-09 | 2026-09-23 |
| microsoft/TRELLIS | Python | [TRELLIS API](https://github.com/microsoft/TRELLIS/issues/65) | 2 | 2024-12-14 | 2025-07-21 |
| microsoft/MLOS | Python | [Refactor: split optimizer-schema.json into multiple files](https://github.com/microsoft/MLOS/issues/867) | 2 | 2024-10-04 | 2024-10-08 |
| microsoft/vscode-black-formatter | Python | [Do not show commands when extension is not activated](https://github.com/microsoft/vscode-black-formatter/issues/514) | 2 | 2024-05-23 | 2026-04-10 |
| microsoft/data-factory-testing-framework | Python | [Improve guidance for fabric setup once git sync and workspace workflow finalized](https://github.com/microsoft/data-factory-testing-framework/issues/84) | 2 | 2024-03-13 | 2024-04-04 |
| microsoft/AzureTRE | Python | [Disable Terraform Checkpointing is all bundles](https://github.com/microsoft/AzureTRE/issues/3497) | 2 | 2023-05-16 | 2025-05-13 |
| microsoft/cvbp | Python | [Cache the dowloaded resnet model](https://github.com/microsoft/cvbp/issues/1) | 2 | 2019-09-04 | 2019-09-07 |
| huggingface/lighteval | Python | [[FT]  Add tests for nanotron](https://github.com/huggingface/lighteval/issues/765) | 3 | 2025-05-21 | 2025-12-04 |
| huggingface/lighteval | Python | [[FT] Manage script and language in the Language enum](https://github.com/huggingface/lighteval/issues/745) | 3 | 2025-05-19 | 2026-11-29 |
| huggingface/lighteval | Python | [[FT] Build in a way to specify specific IDs/Lines in Dataset to use as few-shot examples in the same split](https://github.com/huggingface/lighteval/issues/634) | 3 | 2025-03-21 | 2026-06-16 |
| huggingface/lighteval | Python | [[EVAL] Big-Bench Extra Hard (BBEH)](https://github.com/huggingface/lighteval/issues/600) | 3 | 2025-03-03 | 2025-12-04 |
| huggingface/lighteval | Python | [[FT] LiteLLM concurrency parameters hard-coded](https://github.com/huggingface/lighteval/issues/567) | 3 | 2025-02-16 | 2026-10-08 |
| huggingface/optimum-habana | Python | [Add support for max_length in run_generation](https://github.com/huggingface/optimum-habana/issues/472) | 3 | 2023-10-18 | 2023-10-19 |
| huggingface/transfer-learning-conv-ai | Python | [RuntimeError: shape '[-1, 2, 34]' is invalid for input of size 61710](https://github.com/huggingface/transfer-learning-conv-ai/issues/12) | 3 | 2019-06-04 | 2022-09-02 |
| microsoft/data-formulator | Python | [Docker Support](https://github.com/microsoft/data-formulator/issues/85) | 3 | 2025-02-13 | 2026-03-14 |
| microsoft/PyRIT | Python | [Parent: LLM Vulnerability Scanner Feature Parity with Garak, Giskard, CyberSecEval](https://github.com/microsoft/PyRIT/issues/511) | 3 | 2024-10-30 | 2026-10-06 |
| microsoft/vasim | Python | [Reading in CSVs with glob](https://github.com/microsoft/vasim/issues/18) | 3 | 2024-08-30 | 2026-08-28 |
| microsoft/hummingbird | Python | [MissingConverter: Unable to find converter <class 'sklearn.preprocessing._encoders.OrdinalEncoder'>](https://github.com/microsoft/hummingbird/issues/671) | 3 | 2023-01-06 | 2023-01-10 |
| microsoft/esvit | Python | [args used for first table in README](https://github.com/microsoft/esvit/issues/10) | 3 | 2021-09-29 | 2021-10-25 |
| microsoft/cvbp | Python | [Update TAG to identify all objects in an image](https://github.com/microsoft/cvbp/issues/2) | 3 | 2019-09-16 | 2019-09-18 |
| godotengine/godot-blender-exporter | Python | [Blender object with negative scale](https://github.com/godotengine/godot-blender-exporter/issues/24) | 3 | 2018-05-11 | 2020-10-09 |
| huggingface/lighteval | Python | [[EVAL]: Add more African Benchmarks](https://github.com/huggingface/lighteval/issues/373) | 4 | 2024-10-24 | 2024-11-08 |
| microsoft/BitBLAS | Python | [Example of bitblas/ladder with dtypes like int3, int5, int6, int7](https://github.com/microsoft/BitBLAS/issues/244) | 4 | 2024-11-11 | 2024-12-16 |
| microsoft/data-factory-testing-framework | Python | [Check types of RunParameter to catch errors and give user feedback](https://github.com/microsoft/data-factory-testing-framework/issues/83) | 4 | 2024-03-13 | 2024-04-24 |
| microsoft/InnerEye-DeepLearning | Python | [New directory is not created while using flag --no-train](https://github.com/microsoft/InnerEye-DeepLearning/issues/844) | 4 | 2023-05-22 | 2023-05-30 |
| microsoft/hi-ml | Python | [Code in published packages should not use `logging.info`, but a package-level logger](https://github.com/microsoft/hi-ml/issues/445) | 4 | 2022-06-21 | 2022-11-28 |
| microsoft/qlib | Python | [Refine Qlib's code style reported by pylint and flake8](https://github.com/microsoft/qlib/issues/1007) | 4 | 2022-03-24 | 2026-12-03 |
| microsoft/lisa | Python | [Merge partition information from Blkid and lsblk](https://github.com/microsoft/lisa/issues/1800) | 4 | 2022-03-15 | 2026-09-21 |
| microsoft/Graphormer | Python | [train from scratch on molecule datasets](https://github.com/microsoft/Graphormer/issues/39) | 4 | 2021-11-30 | 2021-12-24 |
| microsoft/azure-quantum-python | Python | [Cirq Job __repr__ method](https://github.com/microsoft/azure-quantum-python/issues/158) | 4 | 2021-10-13 | 2021-10-27 |
| microsoft/lisa | Python | [Reduce code complexity in flake file](https://github.com/microsoft/lisa/issues/1423) | 4 | 2021-07-17 | 2026-10-26 |
| microsoft/pvscbot | Python | [When an issue is closed, remove "info needed"](https://github.com/microsoft/pvscbot/issues/44) | 4 | 2020-01-23 | 2020-01-27 |
| huggingface/nanotron | Python | [[Unit Test] Add unit tests for DistributedTrainer](https://github.com/huggingface/nanotron/issues/90) | 5 | 2024-03-02 | 2024-03-03 |
| huggingface/nanotron | Python | [[Feature] Use CUDA event for measuring elasped time](https://github.com/huggingface/nanotron/issues/88) | 5 | 2024-03-02 | 2026-11-17 |
| huggingface/lighteval | Python | [[FT] showing count in Markdown summary table](https://github.com/huggingface/lighteval/issues/804) | 6 | 2025-06-09 | 2026-11-05 |
| huggingface/lighteval | Python | [[BUG] custom model docs don't run: missing imports](https://github.com/huggingface/lighteval/issues/760) | 6 | 2025-05-21 | 2026-10-14 |
| huggingface/lighteval | Python | [Append revision to filepath in `--output_dir`?](https://github.com/huggingface/lighteval/issues/56) | 6 | 2024-02-26 | 2026-08-30 |
| microsoft/data-formulator | Python | [Expand chart type supports](https://github.com/microsoft/data-formulator/issues/193) | 6 | 2025-11-07 | 2025-12-05 |
| microsoft/0xDeCA10B | Python | [[demo] Add way to search for added data](https://github.com/microsoft/0xDeCA10B/issues/100) | 6 | 2020-10-21 | 2026-01-26 |
| huggingface/lighteval | Python | [[FT] Improve Documentation and Examples](https://github.com/huggingface/lighteval/issues/682) | 7 | 2025-04-21 | 2026-11-23 |
| microsoft/markitdown | Python | [Autonomous Agents, Unite!](https://github.com/microsoft/markitdown/issues/2386) | 7 | 2026-09-04 | 2026-12-02 |
| microsoft/markitdown | Python | [File support: chm support](https://github.com/microsoft/markitdown/issues/14) | 7 | 2024-12-13 | 2026-06-10 |
| microsoft/mssql-django | Python | [Datetime conversion issue with USE_TZ and settings.TIME_ZONE != 'UTC'?](https://github.com/microsoft/mssql-django/issues/371) | 7 | 2024-03-28 | 2026-08-05 |
| microsoft/TransformerCompression | Python | [How to export entire model?](https://github.com/microsoft/TransformerCompression/issues/114) | 8 | 2024-03-06 | 2026-10-20 |
| microsoft/qlib | Python | [Add CI for jupyter notebook example `workflow_by_code.ipynb`](https://github.com/microsoft/qlib/issues/1278) | 8 | 2022-09-02 | 2026-09-01 |
| microsoft/restler-fuzzer | Python | [restler grammar should support fuzzable elements for format: date-span and uri](https://github.com/microsoft/restler-fuzzer/issues/11) | 8 | 2020-10-24 | 2021-10-13 |
| huggingface/lighteval | Python | [[EVAL] Add TUMLU benchmark](https://github.com/huggingface/lighteval/issues/577) | 10 | 2025-02-19 | 2025-05-15 |
| microsoft/markitdown | Python | [Support for .doc extensions](https://github.com/microsoft/markitdown/issues/23) | 16 | 2024-12-14 | 2026-11-29 |
| microsoft/markitdown | Python | [LLM Integration](https://github.com/microsoft/markitdown/issues/12) | 17 | 2024-12-13 | 2026-06-08 |
| microsoft/data-formulator | Python | [Create new data loaders to different resources](https://github.com/microsoft/data-formulator/issues/156) | 18 | 2025-05-13 | 2026-11-12 |
| huggingface/optimum | Python | [Community contribution - `BetterTransformer` integration for more models!](https://github.com/huggingface/optimum/issues/488) | 27 | 2022-11-18 | 2026-09-09 |
| microsoft/TRELLIS | Python | [Can this be used commercially?](https://github.com/microsoft/TRELLIS/issues/41) | 30 | 2024-12-09 | 2025-10-18 |
| microsoft/autogen | Python | [Get current message thread from a group chat team.](https://github.com/microsoft/autogen/issues/6085) | 32 | 2025-03-24 | 2026-09-01 |
| microsoft/TRELLIS | Python | [How to generate 3D assets with more number of faces?](https://github.com/microsoft/TRELLIS/issues/58) | 34 | 2024-12-12 | 2025-01-25 |
| microsoft/TRELLIS | Python | [Setting Up Trellis on Windows](https://github.com/microsoft/TRELLIS/issues/3) | 53 | 2024-12-06 | 2025-11-02 |
| huggingface/peft | Python | [Comparison of Different Fine-Tuning Techniques for Conversational AI](https://github.com/huggingface/peft/issues/2310) | 181 | 2025-01-07 | 2026-11-29 |
| microsoft/QuantumLibraries | Q# | [Constant-depth FANOUT circuit](https://github.com/microsoft/QuantumLibraries/issues/334) | 0 | 2020-09-30 | 2020-10-02 |
| microsoft/QuantumLibraries | Q# | [Function to return indexes of one-bits in an integer](https://github.com/microsoft/QuantumLibraries/issues/266) | 0 | 2020-06-13 | 2020-09-30 |
| microsoft/QuantumLibraries | Q# | [Fix `# See Also` links in API documentation comments](https://github.com/microsoft/QuantumLibraries/issues/338) | 1 | 2020-10-02 | 2020-10-02 |
| microsoft/QuantumLibraries | Q# | [More examples in Q# API documentation comments](https://github.com/microsoft/QuantumLibraries/issues/339) | 4 | 2020-10-02 | 2022-05-02 |
| microsoft/QuantumLibraries | Q# | [Details or example lacking for ResultArrayAsInt function](https://github.com/microsoft/QuantumLibraries/issues/635) | 5 | 2022-10-18 | 2022-10-20 |
| huggingface/ratchet | Rust | [Reduce dependencies! 🗡️](https://github.com/huggingface/ratchet/issues/170) | 0 | 2024-04-17 | 2024-04-17 |
| microsoft/pdblister | Rust | [Default local cache path (short-form server string)](https://github.com/microsoft/pdblister/issues/15) | 0 | 2022-11-11 | 2022-12-02 |
| microsoft/demikernel | Rust | [[pdpix] Provide an Implementation for `getsockname()`](https://github.com/microsoft/demikernel/issues/72) | 0 | 2022-04-06 | 2024-11-26 |
| microsoft/demikernel | Rust | [[inetstack] Compute Default MSS from MTU](https://github.com/microsoft/demikernel/issues/221) | 0 | 2021-12-30 | 2024-10-02 |
| microsoft/com-rs | Rust | [Add v0.3 Changelog](https://github.com/microsoft/com-rs/issues/170) | 0 | 2020-10-07 | 2020-10-07 |
| microsoft/com-rs | Rust | [Switch `ClassAllocation`'s debug implementation to show the inner class's debug output](https://github.com/microsoft/com-rs/issues/169) | 0 | 2020-09-07 | 2020-10-07 |
| microsoft/aici | Rust | [add more lr grammars](https://github.com/microsoft/aici/issues/58) | 1 | 2024-02-12 | 2024-02-12 |
| microsoft/aici | Rust | [add samples to jsctrl readme](https://github.com/microsoft/aici/issues/33) | 1 | 2024-01-19 | 2024-03-11 |
| microsoft/demikernel | Rust | [[build] Support C Format Checking on Windows Build System](https://github.com/microsoft/demikernel/issues/388) | 1 | 2022-12-28 | 2025-08-18 |
| microsoft/demikernel | Rust | [[inetstack] Support Compile-Time Switch for Prioritizing Wildcard Address Lookup](https://github.com/microsoft/demikernel/issues/184) | 1 | 2022-08-04 | 2024-10-02 |
| microsoft/qdk | Rust | [Use M.Q.Convert.DoubleAsStringWithPrecision to trim Doubles printed in the katas](https://github.com/microsoft/qdk/issues/1788) | 2 | 2024-07-24 | 2024-08-23 |
| microsoft/com-rs | Rust | [Add Windows COM Examples](https://github.com/microsoft/com-rs/issues/100) | 2 | 2019-11-02 | 2020-07-01 |
| microsoft/qdk-ec | Rust | [OutcomeSpecificSimulation::reserve_outcomes panics when branch-bit capacity exceeds outcome capacity](https://github.com/microsoft/qdk-ec/issues/235) | 3 | 2026-10-27 | 2026-10-28 |
| microsoft/windows-drivers-rs | Rust | [HID hidport.h headers missing for UMDF build](https://github.com/microsoft/windows-drivers-rs/issues/355) | 3 | 2025-05-14 | 2025-05-14 |
| microsoft/windows-drivers-rs | Rust | [Add `WDF_STRUCTURE_SIZE` macro equivalent](https://github.com/microsoft/windows-drivers-rs/issues/242) | 3 | 2024-11-07 | 2024-12-11 |
| microsoft/aici | Rust | [JSON output doesn't conform to pattern](https://github.com/microsoft/aici/issues/74) | 3 | 2024-03-14 | 2024-03-25 |
| microsoft/qdk | Rust | [[Samples] Investigate redundant Check](https://github.com/microsoft/qdk/issues/1933) | 4 | 2024-09-25 | 2026-09-15 |
| microsoft/demikernel | Rust | [[inetstack] Rely on `SocketAddr` `enum` Rather Than `SocketAddrV4` `struct`](https://github.com/microsoft/demikernel/issues/204) | 4 | 2022-03-29 | 2024-03-27 |
| godotengine/discourse-theme | SCSS | [Change default `green` to our own green for the Solved questions](https://github.com/godotengine/discourse-theme/issues/14) | 0 | 2024-03-25 | 2024-04-10 |
| godotengine/discourse-theme | SCSS | [Make tag and tag count more distinct](https://github.com/godotengine/discourse-theme/issues/11) | 0 | 2023-12-10 | 2023-12-10 |
| godotengine/discourse-theme | SCSS | [Categories are not rounded on mobile](https://github.com/godotengine/discourse-theme/issues/3) | 0 | 2023-11-23 | 2023-12-10 |
| godotengine/discourse-theme | SCSS | [Search bar should not cover full width on mobile](https://github.com/godotengine/discourse-theme/issues/2) | 0 | 2023-11-23 | 2023-12-10 |
| godotengine/discourse-theme | SCSS | [Remove the "Sign Up" button from navbar](https://github.com/godotengine/discourse-theme/issues/15) | 2 | 2024-04-10 | 2024-04-10 |
| microsoft/hyperspace | Scala | [Throw proper error messages when the previous version's meta-data can no longer be read.](https://github.com/microsoft/hyperspace/issues/262) | 0 | 2020-11-19 | 2020-11-23 |
| microsoft/hyperspace | Scala | [[FEATURE REQUEST]: Minor clean ups in IndexLogEntry](https://github.com/microsoft/hyperspace/issues/181) | 0 | 2020-10-05 | 2020-10-10 |
| microsoft/hyperspace | Scala | [Inconsistent behavior in python's hyperspace.explain after df.explain from scala version of hyperspace.explain](https://github.com/microsoft/hyperspace/issues/37) | 0 | 2020-06-24 | 2020-07-08 |
| microsoft/hyperspace | Scala | [[Bug] Hyperspace.explain does not display "Indexes used" if indexes are incrementally refreshed](https://github.com/microsoft/hyperspace/issues/432) | 1 | 2021-04-26 | 2022-02-04 |
| microsoft/hyperspace | Scala | [Update explain api to not display index data version folder in "Index Selected" output](https://github.com/microsoft/hyperspace/issues/251) | 1 | 2020-11-11 | 2022-01-24 |
| microsoft/hyperspace | Scala | [Update azure-pipelines.yml to build C#/Scala example apps](https://github.com/microsoft/hyperspace/issues/96) | 1 | 2020-07-23 | 2021-06-30 |
| microsoft/hyperspace | Scala | [Enhance logging throughout the code](https://github.com/microsoft/hyperspace/issues/66) | 3 | 2020-06-24 | 2020-10-29 |
| microsoft/hyperspace | Scala | [deleteOldVersions API](https://github.com/microsoft/hyperspace/issues/118) | 5 | 2020-08-07 | 2021-07-08 |
| microsoft/hyperspace | Scala | [Explain output shows indexes picked but doesn't show them in "Indexes Used" section](https://github.com/microsoft/hyperspace/issues/252) | 6 | 2020-11-11 | 2020-11-19 |
| mattermost/mattermost-gitpod-config | Shell | [Improve development flow of opening the Mattermost webapp automatically](https://github.com/mattermost/mattermost-gitpod-config/issues/49) | 0 | 2023-11-28 | 2023-11-28 |
| hashicorp/vault-helm | Shell | [Using --set on server.nodeSelector does not work ?](https://github.com/hashicorp/vault-helm/issues/203) | 1 | 2020-02-18 | 2023-12-27 |
| mattermost/mattermost-gitpod-config | Shell | [If a the workspace repo doesn't define `.gitpod/*.sh` files, we shouldn't try to run them](https://github.com/mattermost/mattermost-gitpod-config/issues/50) | 1 | 2023-11-28 | 2026-11-18 |
| hashicorp/waypoint-helm | Smarty | [An ability to define Tolerations for Server and Runner StatefulSets](https://github.com/hashicorp/waypoint-helm/issues/42) | 1 | 2022-07-08 | 2022-07-13 |
| huggingface/sam2-studio | Swift | [Model download selector](https://github.com/huggingface/sam2-studio/issues/28) | 1 | 2024-10-01 | 2024-10-01 |
| huggingface/chat-macOS | Swift | [[Feature Request] System Prompt Support](https://github.com/huggingface/chat-macOS/issues/35) | 2 | 2024-11-06 | 2024-12-03 |
| huggingface/chat-macOS | Swift | [Asking "what time is it?" will always return the local time of Paris, regardless of your location (⌘R+)](https://github.com/huggingface/chat-macOS/issues/7) | 2 | 2024-09-24 | 2024-10-23 |
| huggingface/chat-macOS | Swift | [Add custom LLM API ](https://github.com/huggingface/chat-macOS/issues/18) | 5 | 2024-09-27 | 2025-02-14 |
| huggingface/sam2-studio | Swift | [Video support estimated release date?](https://github.com/huggingface/sam2-studio/issues/25) | 26 | 2024-09-28 | 2026-01-31 |
| microsoft/fhir-server | TSQL | [Incorrect code for _revinclude bad request](https://github.com/microsoft/fhir-server/issues/1319) | 2 | 2020-10-01 | 2021-10-21 |
| microsoft/sarif-vscode-extension | TypeScript | [Convert to using `openRepository` API](https://github.com/microsoft/sarif-vscode-extension/issues/525) | 0 | 2023-09-21 | 2023-09-21 |
| microsoft/devicescript | TypeScript | [support for signalr protocol](https://github.com/microsoft/devicescript/issues/625) | 0 | 2023-09-18 | 2023-09-18 |
| microsoft/devicescript | TypeScript | [AT Command framework](https://github.com/microsoft/devicescript/issues/585) | 0 | 2023-07-24 | 2023-07-24 |
| microsoft/devicescript | TypeScript | [reactive UI framework for LED strips](https://github.com/microsoft/devicescript/issues/583) | 0 | 2023-07-23 | 2023-07-23 |
| microsoft/devicescript | TypeScript | [perlin noise library](https://github.com/microsoft/devicescript/issues/582) | 0 | 2023-07-23 | 2023-07-23 |
| microsoft/azuredatastudio | TypeScript | [Make it possible to choose naming format of created dacpac-files](https://github.com/microsoft/azuredatastudio/issues/23380) | 0 | 2023-06-13 | 2023-06-13 |
| microsoft/Commercial-Marketplace-SaaS-API-Emulator | TypeScript | [Purchase of per-seat offer allows zero or negative seat count](https://github.com/microsoft/Commercial-Marketplace-SaaS-API-Emulator/issues/55) | 0 | 2023-06-02 | 2023-06-02 |
| microsoft/devicescript | TypeScript | [support for read* on buffer](https://github.com/microsoft/devicescript/issues/347) | 0 | 2023-04-17 | 2023-07-21 |
| microsoft/devicescript | TypeScript | [crc lib](https://github.com/microsoft/devicescript/issues/291) | 0 | 2023-03-28 | 2023-06-26 |
| microsoft/devicescript | TypeScript | [hex rendering of numbers?](https://github.com/microsoft/devicescript/issues/274) | 0 | 2023-03-25 | 2023-06-26 |
| microsoft/SandDance | TypeScript | [Point scale max/min](https://github.com/microsoft/SandDance/issues/520) | 0 | 2022-08-15 | 2023-02-07 |
| microsoft/vscode-java-dependency | TypeScript | [Add option to reveal the selected path in vscode explorer view](https://github.com/microsoft/vscode-java-dependency/issues/615) | 0 | 2022-05-20 | 2023-04-14 |
| microsoft/rural-crowdsourcing-toolkit | TypeScript | [Remove partial users after verifying otp](https://github.com/microsoft/rural-crowdsourcing-toolkit/issues/73) | 0 | 2021-05-25 | 2021-05-25 |
| microsoft/spektate | TypeScript | [Identity provider in Spektate](https://github.com/microsoft/spektate/issues/168) | 0 | 2021-05-07 | 2021-05-07 |
| microsoft/boll | TypeScript | [Override ruleset glob in configuration](https://github.com/microsoft/boll/issues/70) | 0 | 2021-03-10 | 2021-03-10 |
| microsoft/WebTemplateStudio | TypeScript | [Generation progress messages displays in your PC language rather than in English](https://github.com/microsoft/WebTemplateStudio/issues/1634) | 0 | 2020-10-20 | 2021-05-18 |
| microsoft/azuredatastudio | TypeScript | [Way to select/set active Pre/Post-deployment script in project](https://github.com/microsoft/azuredatastudio/issues/11955) | 0 | 2020-08-25 | 2022-12-08 |
| microsoft/react-native-dualscreen | TypeScript | [RssReader sample needs to be updated to 0.1.0](https://github.com/microsoft/react-native-dualscreen/issues/40) | 0 | 2020-05-18 | 2021-03-31 |
| microsoft/SandDance | TypeScript | [Right click handler/renderer for marks](https://github.com/microsoft/SandDance/issues/160) | 0 | 2019-12-26 | 2020-05-21 |
| microsoft/ApplicationInsights-JS | TypeScript | [Stubbed startTrackPage/stopTrackPage should have correct timestamp](https://github.com/microsoft/ApplicationInsights-JS/issues/300) | 0 | 2016-08-29 | 2021-10-01 |
| hashicorp/terraform-cdk | TypeScript | [Support `setup-terraform` action (with the default wrapper)](https://github.com/hashicorp/terraform-cdk/issues/1020) | 0 | 2021-09-15 | 2023-06-02 |
| mattermost/mattermost-test-management | TypeScript | [feat: add validation to custom field's "Location"](https://github.com/mattermost/mattermost-test-management/issues/25) | 0 | 2022-11-25 | 2024-01-30 |
| decentraland/ui2 | TypeScript | [Change JumpIn component behavior](https://github.com/decentraland/ui2/issues/284) | 0 | 2025-09-26 | 2025-09-26 |
| decentraland/catalyst-client | TypeScript | [Add missing endpoints to Lambdas Client (review the other clients) to keep it up to date](https://github.com/decentraland/catalyst-client/issues/479) | 0 | 2025-09-24 | 2025-09-24 |
| decentraland/ui2 | TypeScript | [UI issues in notifications](https://github.com/decentraland/ui2/issues/281) | 0 | 2025-09-19 | 2025-09-19 |
| decentraland/jump-site | TypeScript | [[Jump Site] - Fix the thumbnails for the scenes and events are not correctly scaled.](https://github.com/decentraland/jump-site/issues/53) | 0 | 2025-07-03 | 2026-03-13 |
| decentraland/creator-hub | TypeScript | [Publish status/history improvements](https://github.com/decentraland/creator-hub/issues/338) | 0 | 2024-12-13 | 2024-12-13 |
| decentraland/creator-hub | TypeScript | [Field width wide as longest option, not current value](https://github.com/decentraland/creator-hub/issues/200) | 0 | 2024-04-29 | 2026-03-16 |
| decentraland/builder | TypeScript | [Item badges have broken styles in the Third Party Collections detail page](https://github.com/decentraland/builder/issues/2733) | 0 | 2023-07-10 | 2023-07-10 |
| decentraland/decentraland-connect | TypeScript | [Remove unussed network rpc urls](https://github.com/decentraland/decentraland-connect/issues/59) | 0 | 2023-06-09 | 2023-06-09 |
| decentraland/account | TypeScript | [The withdrawal from Polygon modal styles are broken](https://github.com/decentraland/account/issues/277) | 0 | 2023-05-23 | 2023-06-22 |
| decentraland/marketplace | TypeScript | [Wait until all the profiles are loaded before showing the modal with list of users that picks the item](https://github.com/decentraland/marketplace/issues/1620) | 0 | 2023-04-27 | 2023-07-06 |
| decentraland/account | TypeScript | [Change alias is shown when the user has no names](https://github.com/decentraland/account/issues/264) | 0 | 2023-04-12 | 2023-04-12 |
| decentraland/builder | TypeScript | [Wrong items left to curate for third parties without items to curate](https://github.com/decentraland/builder/issues/2573) | 0 | 2023-03-24 | 2023-03-24 |
| decentraland/builder | TypeScript | [Third party checkboxes being grayed out but functional](https://github.com/decentraland/builder/issues/2572) | 0 | 2023-03-24 | 2023-03-24 |
| decentraland/governance | TypeScript | [Formatting within comments is not displayed correctly](https://github.com/decentraland/governance/issues/776) | 0 | 2023-03-02 | 2023-03-02 |
| decentraland/marketplace | TypeScript | [Move the view listing button from the rental box to the top card in the land management page](https://github.com/decentraland/marketplace/issues/1393) | 0 | 2023-02-07 | 2023-04-12 |
| decentraland/marketplace | TypeScript | [Add a message explaining how bids are going to be affected in the confirm rental listing modal](https://github.com/decentraland/marketplace/issues/1390) | 0 | 2023-02-07 | 2023-04-12 |
| decentraland/builder | TypeScript | [Avoid letting the user click the Enable collection button if the enabling process is pending](https://github.com/decentraland/builder/issues/2489) | 0 | 2022-12-20 | 2023-04-06 |
| decentraland/builder | TypeScript | [I can sign the approve collection transaction and close the modal a few seconds after](https://github.com/decentraland/builder/issues/2488) | 0 | 2022-12-20 | 2023-04-06 |
| decentraland/marketplace | TypeScript | [Add a link to the documentation in the confirm listing modal](https://github.com/decentraland/marketplace/issues/1078) | 0 | 2022-11-30 | 2023-04-12 |
| decentraland/marketplace | TypeScript | [Add a link to the operator's documentation in the confirm rent modal](https://github.com/decentraland/marketplace/issues/1045) | 0 | 2022-11-25 | 2023-04-12 |
| decentraland/marketplace | TypeScript | [Add a tooltip to the proceed button if the price is not set in the confirm rent modal](https://github.com/decentraland/marketplace/issues/1037) | 0 | 2022-11-24 | 2023-04-06 |
| decentraland/decentraland-connect | TypeScript | [Unhandled PollingBlockTracker error crashes the explorer](https://github.com/decentraland/decentraland-connect/issues/41) | 0 | 2022-11-14 | 2022-11-16 |
| decentraland/builder | TypeScript | [The Editor pagination component redirects to the wrong page](https://github.com/decentraland/builder/issues/2410) | 0 | 2022-11-09 | 2022-11-09 |
| decentraland/builder | TypeScript | [Make the Catalyst deployment of non third party wearables queued](https://github.com/decentraland/builder/issues/2389) | 0 | 2022-10-27 | 2023-04-12 |
| decentraland/builder | TypeScript | [Add tests for ens module sagas ](https://github.com/decentraland/builder/issues/2274) | 0 | 2022-08-25 | 2023-04-13 |
| decentraland/marketplace | TypeScript | [[Browse Page] Add Rarities + Collections filters](https://github.com/decentraland/marketplace/issues/737) | 0 | 2022-07-06 | 2022-10-31 |
| decentraland/builder-server | TypeScript | [Stop accepting isPublished, isApproved, minters and managers properties](https://github.com/decentraland/builder-server/issues/553) | 0 | 2022-06-30 | 2022-06-30 |
| decentraland/builder-server | TypeScript | [Stop accepting the id field for Collections on Collections creation](https://github.com/decentraland/builder-server/issues/552) | 0 | 2022-06-30 | 2023-04-12 |
| decentraland/builder | TypeScript | [The loading slots icon breaks the header style while loading](https://github.com/decentraland/builder/issues/1970) | 0 | 2022-04-14 | 2022-06-22 |
| decentraland/builder | TypeScript | [Refactor the ConfirmDelete modal to be used everywhere a delete confirmation is needed](https://github.com/decentraland/builder/issues/1959) | 0 | 2022-04-11 | 2022-04-11 |
| decentraland/builder | TypeScript | [Curation table columns don't have enough padding](https://github.com/decentraland/builder/issues/1944) | 0 | 2022-04-07 | 2022-06-20 |
| decentraland/builder | TypeScript | [Rejecting the transaction in the approval modal shows an unreadable error](https://github.com/decentraland/builder/issues/1924) | 0 | 2022-04-01 | 2022-06-20 |
| decentraland/builder | TypeScript | [Closing the Metamask window when signing the TP approval doesn't show an error](https://github.com/decentraland/builder/issues/1923) | 0 | 2022-04-01 | 2022-06-20 |
| decentraland/builder | TypeScript | [Render the Merkle Tree root in the approval flow modal](https://github.com/decentraland/builder/issues/1865) | 0 | 2022-03-18 | 2022-10-27 |
| decentraland/builder | TypeScript | [Use the builder client to fetch the approval data](https://github.com/decentraland/builder/issues/1855) | 0 | 2022-03-15 | 2022-06-20 |
| decentraland/marketplace | TypeScript | [Check why 2 requests to fetch the store are sent at the same time](https://github.com/decentraland/marketplace/issues/575) | 0 | 2022-03-11 | 2022-12-29 |
| decentraland/decentraland-dapps | TypeScript | [Support Trezor for meta txs](https://github.com/decentraland/decentraland-dapps/issues/220) | 0 | 2022-03-08 | 2022-07-04 |
| decentraland/builder | TypeScript | [Fix disabled Dropdown Items not showing Popup component](https://github.com/decentraland/builder/issues/1810) | 0 | 2022-02-28 | 2022-02-28 |
| decentraland/builder | TypeScript | [Update TAC for publishing wearables](https://github.com/decentraland/builder/issues/1789) | 0 | 2022-02-14 | 2022-02-14 |
| decentraland/marketplace | TypeScript | [Move Mint Item functionality to the marketplace](https://github.com/decentraland/marketplace/issues/543) | 0 | 2022-01-26 | 2022-11-29 |
| decentraland/builder | TypeScript | [Add a search bar to the /collections list](https://github.com/decentraland/builder/issues/1742) | 0 | 2022-01-24 | 2024-04-26 |
| decentraland/builder | TypeScript | [Order items by blockchain Id in the builder](https://github.com/decentraland/builder/issues/1735) | 0 | 2022-01-21 | 2022-01-21 |
| decentraland/decentraland-connect | TypeScript | [Remove unused files from the public release](https://github.com/decentraland/decentraland-connect/issues/28) | 0 | 2022-01-04 | 2022-07-04 |
| decentraland/builder | TypeScript | [Multiple mints set invalid values](https://github.com/decentraland/builder/issues/1690) | 0 | 2021-12-06 | 2024-04-30 |
| decentraland/account | TypeScript | [Enhance transaction modals](https://github.com/decentraland/account/issues/167) | 0 | 2021-11-16 | 2022-06-23 |
| decentraland/builder | TypeScript | [Show progress bar on Upload Files modal](https://github.com/decentraland/builder/issues/1614) | 0 | 2021-10-15 | 2023-04-12 |
| decentraland/builder | TypeScript | [Broken link on publish collection Content Policy](https://github.com/decentraland/builder/issues/1588) | 0 | 2021-10-07 | 2022-10-31 |
| decentraland/kernel | TypeScript | [Move empty parcels to their own repository](https://github.com/decentraland/kernel/issues/794) | 0 | 2021-08-16 | 2023-01-06 |
| decentraland/builder | TypeScript | [Add a tooltip to the publish button to explain the user what is needed to publish a collection](https://github.com/decentraland/builder/issues/1485) | 0 | 2021-07-22 | 2021-09-22 |
| decentraland/builder | TypeScript | [Show collection/item name/description errors onChange](https://github.com/decentraland/builder/issues/1461) | 0 | 2021-06-30 | 2021-07-01 |
| decentraland/builder | TypeScript | [Refactor: The sagas for collaborators and minters are almost identical](https://github.com/decentraland/builder/issues/1451) | 0 | 2021-06-17 | 2024-04-30 |
| decentraland/builder | TypeScript | [Show a more detailed view of the changes to collaborators/minters](https://github.com/decentraland/builder/issues/1450) | 0 | 2021-06-17 | 2022-10-31 |
| decentraland/decentraland-dapps | TypeScript | [Make the track function `add` generic so we can type the action it supplies](https://github.com/decentraland/decentraland-dapps/issues/143) | 0 | 2021-05-18 | 2022-07-04 |
| decentraland/decentraland-connect | TypeScript | [Consider tracking provider method usage](https://github.com/decentraland/decentraland-connect/issues/13) | 0 | 2021-03-11 | 2022-07-04 |
| decentraland/builder | TypeScript | [[ENS] There's no name check before authorising MANA which can lead to a loss of funds](https://github.com/decentraland/builder/issues/1246) | 0 | 2021-02-10 | 2022-10-31 |
| decentraland/explorer | TypeScript | [Add new AvatarModifier: Force camera mode](https://github.com/decentraland/explorer/issues/1948) | 0 | 2021-01-19 | 2021-08-04 |
| decentraland/atlas-server | TypeScript | [Add a redirect or message with a link to the documentation at /](https://github.com/decentraland/atlas-server/issues/3) | 0 | 2020-12-14 | 2020-12-14 |
| microsoft/scope | TypeScript | [Allow editing Azure AI Foundry model](https://github.com/microsoft/scope/issues/1386) | 1 | 2026-08-31 | 2026-11-29 |
| microsoft/scope | TypeScript | [Clarify that prompt features only categorize prompts, don't impact runs](https://github.com/microsoft/scope/issues/1276) | 1 | 2026-07-29 | 2026-09-25 |
| microsoft/scope | TypeScript | [Document model lifecycle and deprecation process](https://github.com/microsoft/scope/issues/1275) | 1 | 2026-07-29 | 2026-09-28 |
| microsoft/genaiscript | TypeScript | [Open Telemetry](https://github.com/microsoft/genaiscript/issues/1323) | 1 | 2025-03-19 | 2025-03-19 |
| microsoft/Game-Control-Puzzle-Event-Administration-Tools | TypeScript | [Per team and per puzzle activity feeds](https://github.com/microsoft/Game-Control-Puzzle-Event-Administration-Tools/issues/81) | 1 | 2025-03-02 | 2026-09-11 |
| microsoft/compose-language-service | TypeScript | [Incomplete compose autocomplete](https://github.com/microsoft/compose-language-service/issues/148) | 1 | 2024-08-23 | 2025-03-21 |
| microsoft/azure-pipelines-terraform | TypeScript | [Implement signature verification of Terraform binaries instead of blindly trusting CDN](https://github.com/microsoft/azure-pipelines-terraform/issues/233) | 1 | 2024-08-13 | 2024-08-21 |
| microsoft/Game-Control-Puzzle-Event-Administration-Tools | TypeScript | [Setting an HTML content item with no text in it crashes the page](https://github.com/microsoft/Game-Control-Puzzle-Event-Administration-Tools/issues/36) | 1 | 2024-05-16 | 2025-03-01 |
| microsoft/SandDance | TypeScript | [Restore sand dance session from exported html](https://github.com/microsoft/SandDance/issues/694) | 1 | 2024-02-21 | 2025-12-13 |
| microsoft/devicescript | TypeScript | [Unfinished javascript spec](https://github.com/microsoft/devicescript/issues/683) | 1 | 2024-02-06 | 2024-03-02 |
| microsoft/use-disposable | TypeScript | [A new freely usable implementation of use-disposable](https://github.com/microsoft/use-disposable/issues/26) | 1 | 2023-12-29 | 2024-01-02 |
| microsoft/vscode-powerquery-sdk | TypeScript | [Power Query SDK for Visual Studio Code Offline Install](https://github.com/microsoft/vscode-powerquery-sdk/issues/287) | 1 | 2023-09-22 | 2024-01-26 |
| microsoft/vscode-containers | TypeScript | [Allow compose pause/unpause containers](https://github.com/microsoft/vscode-containers/issues/110) | 1 | 2023-07-28 | 2025-06-03 |
| microsoft/devicescript | TypeScript | [flex-box layout + rendering engine](https://github.com/microsoft/devicescript/issues/567) | 1 | 2023-07-20 | 2023-07-20 |
| microsoft/azuredatastudio | TypeScript | [Use async/await in accountManagementService APIs](https://github.com/microsoft/azuredatastudio/issues/21502) | 1 | 2023-01-03 | 2023-01-04 |
| microsoft/live-share-sdk | TypeScript | [[Feature Request]: Double arrow stroke arrow support](https://github.com/microsoft/live-share-sdk/issues/227) | 1 | 2022-12-02 | 2026-05-02 |
| microsoft/vscode-azurearmtools | TypeScript | [[Suggestion] Code Lens for Variables and Parameters in usage in Resources](https://github.com/microsoft/vscode-azurearmtools/issues/1535) | 1 | 2022-11-07 | 2023-03-13 |
| microsoft/SandDance | TypeScript | [[feature] legend improvements](https://github.com/microsoft/SandDance/issues/399) | 1 | 2022-01-20 | 2023-02-08 |
| microsoft/azuredatastudio | TypeScript | [schema compare when sql project is loaded should select the project as default](https://github.com/microsoft/azuredatastudio/issues/18073) | 1 | 2022-01-13 | 2022-12-08 |
| microsoft/SandDance | TypeScript | [Unable to install the extension using jupyter labextension](https://github.com/microsoft/SandDance/issues/361) | 1 | 2021-08-04 | 2021-10-21 |
| microsoft/responsible-ai-toolbox | TypeScript | [[Error Analysis] Support for bringing in features that are not being used by the model but useful for error analysis](https://github.com/microsoft/responsible-ai-toolbox/issues/571) | 1 | 2021-06-02 | 2021-12-30 |
| microsoft/react-native-dualscreen | TypeScript | [Capture API docs more formally than the original issue markdown](https://github.com/microsoft/react-native-dualscreen/issues/72) | 1 | 2021-03-18 | 2021-03-31 |
| microsoft/vscode-extension-telemetry | TypeScript | [Add additional optOut key](https://github.com/microsoft/vscode-extension-telemetry/issues/54) | 1 | 2020-10-07 | 2021-10-07 |
| microsoft/SandDance | TypeScript | [How to find the radial view chart?](https://github.com/microsoft/SandDance/issues/253) | 1 | 2020-07-11 | 2020-07-13 |
| microsoft/react-native-dualscreen | TypeScript | [Confirm TwoPaneView gracefully falls back to one pane on non-dual-screen devices](https://github.com/microsoft/react-native-dualscreen/issues/29) | 1 | 2020-05-05 | 2021-03-31 |
| microsoft/azuredatastudio | TypeScript | [Dacpac wizard hangs indefinitely when given invalid path for Deploy](https://github.com/microsoft/azuredatastudio/issues/6983) | 1 | 2019-08-27 | 2022-12-06 |
| microsoft/MHA | TypeScript | [Rule: Alert when From and Reply-To are different](https://github.com/microsoft/MHA/issues/21) | 1 | 2017-12-12 | 2018-09-04 |
| hashicorp/terraform-cdk | TypeScript | [CLI UX: Nicer output for `cdktf synth` if there are no stacks in an app](https://github.com/hashicorp/terraform-cdk/issues/2793) | 1 | 2023-04-12 | 2023-05-28 |
| hashicorp/terraform-cdk | TypeScript | [Support `local-exec` `quiet` attribute](https://github.com/hashicorp/terraform-cdk/issues/2702) | 1 | 2023-03-09 | 2023-06-01 |
| hashicorp/terraform-cdk | TypeScript | [Additional-python-google-resources-examples](https://github.com/hashicorp/terraform-cdk/issues/1211) | 1 | 2021-10-25 | 2023-06-02 |
| hashicorp/terraform-cdk | TypeScript | [Method chaining with addProvider()](https://github.com/hashicorp/terraform-cdk/issues/900) | 1 | 2021-08-09 | 2023-06-02 |
| mattermost/mattermost-plugin-google-calendar | TypeScript | [`/gcal viewcal` and daily summary show up declined events](https://github.com/mattermost/mattermost-plugin-google-calendar/issues/53) | 1 | 2023-09-06 | 2023-10-13 |
| mattermost/mattermost-test-management | TypeScript | [Display Errors and Files name in which they occurr](https://github.com/mattermost/mattermost-test-management/issues/20) | 1 | 2022-11-23 | 2022-11-24 |
| mattermost/mattermost-plugin-google-calendar | TypeScript | [Improve error handling in `completeCalendar` to avoid panic](https://github.com/mattermost/mattermost-plugin-google-calendar/issues/8) | 1 | 2020-04-23 | 2021-10-02 |
| freeCodeCamp/chapter | TypeScript | [Updating Different Users section in contribution guide](https://github.com/freeCodeCamp/chapter/issues/1914) | 1 | 2022-11-17 | 2022-11-20 |
| cncf/techdocs | TypeScript | [[Analytics] Document alternative analytics platforms available to projects, and offer guidelines](https://github.com/cncf/techdocs/issues/283) | 1 | 2024-12-16 | 2026-11-24 |
| decentraland/builder | TypeScript | [Add a search bar to NAMEs list](https://github.com/decentraland/builder/issues/3330) | 1 | 2025-12-26 | 2025-12-27 |
| decentraland/auth | TypeScript | [Migrate getAnalytics to useAnalytics Hook](https://github.com/decentraland/auth/issues/198) | 1 | 2025-10-02 | 2026-09-16 |
| decentraland/marketplace | TypeScript | [Capitalize land filter words](https://github.com/decentraland/marketplace/issues/1395) | 1 | 2023-02-07 | 2023-05-23 |
| decentraland/builder | TypeScript | [Create auto-assign button on mint items from collection modal](https://github.com/decentraland/builder/issues/2442) | 1 | 2022-11-22 | 2023-04-12 |
| decentraland/builder | TypeScript | [Add +- buttons to number input in mint items from collection](https://github.com/decentraland/builder/issues/2443) | 1 | 2022-11-22 | 2023-04-12 |
| decentraland/marketplace | TypeScript | [Inject `title` and description for each page](https://github.com/decentraland/marketplace/issues/603) | 1 | 2022-04-10 | 2023-11-07 |
| decentraland/builder | TypeScript | [Add link to documentation in the id field when creating TP collections](https://github.com/decentraland/builder/issues/1844) | 1 | 2022-03-14 | 2022-06-22 |
| decentraland/decentraland-dapps | TypeScript | [Always show metamask button enable](https://github.com/decentraland/decentraland-dapps/issues/186) | 1 | 2021-10-15 | 2022-10-27 |
| decentraland/builder | TypeScript | [Assigned Parcel Name dissapears after changing language](https://github.com/decentraland/builder/issues/1540) | 1 | 2021-09-07 | 2022-10-27 |
| decentraland/explorer | TypeScript | [Switch to `?x=1&y=2` instead of `?position=1%C02`](https://github.com/decentraland/explorer/issues/1430) | 1 | 2020-10-14 | 2021-08-05 |
| decentraland/explorer | TypeScript | [Blocking error on console: "Warning: Unsupported graphics API WebGL 2.0"](https://github.com/decentraland/explorer/issues/1333) | 1 | 2020-09-21 | 2020-10-21 |
| huggingface/huggingface.js | TypeScript | [Maximize button not working properly on Hosted inference API block](https://github.com/huggingface/huggingface.js/issues/335) | 2 | 2023-01-30 | 2023-11-24 |
| microsoft/scope | TypeScript | [Improve UX when listing all runs](https://github.com/microsoft/scope/issues/766) | 2 | 2026-07-29 | 2026-10-08 |
| microsoft/scope | TypeScript | [consider a different UX for the Run details UI](https://github.com/microsoft/scope/issues/765) | 2 | 2026-07-29 | 2026-11-04 |
| microsoft/scope | TypeScript | [The workspace snapshot archive should include the dot files and dot folders](https://github.com/microsoft/scope/issues/606) | 2 | 2026-07-29 | 2026-10-20 |
| microsoft/vscode-containers | TypeScript | [Add “Compose Pull / Update All Images” command for Docker Compose projects](https://github.com/microsoft/vscode-containers/issues/414) | 2 | 2026-03-11 | 2026-08-24 |
| microsoft/Agent365-nodejs | TypeScript | [Convert "test-agents" into E2E tests](https://github.com/microsoft/Agent365-nodejs/issues/15) | 2 | 2025-10-29 | 2026-11-10 |
| microsoft/vscode-python-debugger | TypeScript | [Add a `debugpy.sh` for the no-config debugging](https://github.com/microsoft/vscode-python-debugger/issues/651) | 2 | 2025-03-05 | 2026-11-17 |
| microsoft/devicescript | TypeScript | [decodeURIComponent](https://github.com/microsoft/devicescript/issues/600) | 2 | 2023-08-05 | 2024-02-26 |
| microsoft/quantum-viz.js | TypeScript | [Invisible gate for idles/no-ops](https://github.com/microsoft/quantum-viz.js/issues/66) | 2 | 2022-06-02 | 2022-06-10 |
| microsoft/SandDance | TypeScript | [i18n Support](https://github.com/microsoft/SandDance/issues/402) | 2 | 2022-01-24 | 2023-02-08 |
| microsoft/SandDance | TypeScript | [Search Option for dropdowns.](https://github.com/microsoft/SandDance/issues/398) | 2 | 2022-01-15 | 2022-01-19 |
| microsoft/quantum-viz.js | TypeScript | [Include sample circuits as part of package](https://github.com/microsoft/quantum-viz.js/issues/30) | 2 | 2021-06-04 | 2025-10-02 |
| microsoft/SandDance | TypeScript | [Feature Request: Support for Databricks](https://github.com/microsoft/SandDance/issues/284) | 2 | 2020-11-18 | 2020-11-19 |
| microsoft/azuredatastudio | TypeScript | [DacFx wizard: Extremely Large Versions Incorrectly Pass Validation](https://github.com/microsoft/azuredatastudio/issues/10450) | 2 | 2020-05-15 | 2022-12-06 |
| microsoft/vscode-containers | TypeScript | [[Intermittent]Fail to terminate and restart task docker-build when the task is already active](https://github.com/microsoft/vscode-containers/issues/125) | 2 | 2020-01-22 | 2025-06-03 |
| microsoft/beachball | TypeScript | [Feature: show a nice summary of the bumped state after `bumpInPlace`](https://github.com/microsoft/beachball/issues/238) | 2 | 2020-01-15 | 2020-01-15 |
| microsoft/SandDance | TypeScript | [Feature request : import/export configuration from/to json](https://github.com/microsoft/SandDance/issues/115) | 2 | 2019-10-14 | 2023-01-04 |
| hashicorp/terraform-cdk | TypeScript | [Typo in Tokenizer code?](https://github.com/hashicorp/terraform-cdk/issues/2709) | 2 | 2023-03-09 | 2023-06-02 |
| cncf/techdocs | TypeScript | [GDPR](https://github.com/cncf/techdocs/issues/134) | 2 | 2022-08-19 | 2026-11-24 |
| decentraland/marketplace | TypeScript | [It's hard to detect when the kebab menu of the ListCard is clickable](https://github.com/decentraland/marketplace/issues/1866) | 2 | 2023-06-22 | 2023-07-31 |
| decentraland/marketplace | TypeScript | [Show full name when hovering over Lands and Wearables](https://github.com/decentraland/marketplace/issues/590) | 2 | 2022-02-07 | 2024-08-23 |
| huggingface/chat-ui | TypeScript | [Load past conversations using the most recent leaf to determine the visible conversation tree.](https://github.com/huggingface/chat-ui/issues/1208) | 3 | 2024-05-28 | 2024-07-06 |
| microsoft/vscode-containers | TypeScript | [Add presentation options to Docker extension's compose commands](https://github.com/microsoft/vscode-containers/issues/350) | 3 | 2026-01-22 | 2026-08-12 |
| microsoft/azure-pipelines-terraform | TypeScript | [Terraform tool installer does not allow to specify specific download url](https://github.com/microsoft/azure-pipelines-terraform/issues/28) | 3 | 2021-02-04 | 2024-10-15 |
| hashicorp/terraform-cdk | TypeScript | [Support kubernetes backend](https://github.com/hashicorp/terraform-cdk/issues/1628) | 3 | 2022-03-19 | 2023-06-01 |
| hashicorp/terraform-cdk | TypeScript | [API docs: Add docs to Terraform backends](https://github.com/hashicorp/terraform-cdk/issues/1268) | 3 | 2021-11-08 | 2023-06-28 |
| cncf/techdocs | TypeScript | [Create docs localization guide](https://github.com/cncf/techdocs/issues/153) | 3 | 2022-11-03 | 2026-11-20 |
| huggingface/chat-ui | TypeScript | [Add option for users to customize search engines in settings page](https://github.com/huggingface/chat-ui/issues/1756) | 4 | 2025-03-15 | 2026-05-09 |
| huggingface/chat-ui | TypeScript | [Chrome app icon on macOS](https://github.com/huggingface/chat-ui/issues/1439) | 4 | 2024-08-27 | 2026-05-07 |
| microsoft/azuredatastudio | TypeScript | [Move Add database reference validation error message](https://github.com/microsoft/azuredatastudio/issues/13731) | 4 | 2020-12-08 | 2022-12-08 |
| microsoft/vscode-js-profile-visualizer | TypeScript | [Provide information on other profiling tools](https://github.com/microsoft/vscode-js-profile-visualizer/issues/22) | 4 | 2020-10-09 | 2021-06-02 |
| microsoft/SandDance | TypeScript | [Pass Vega specification to Vega Editor for preview and edits](https://github.com/microsoft/SandDance/issues/152) | 4 | 2019-12-15 | 2020-10-15 |
| microsoft/vscode-containers | TypeScript | [Add "unpause" option to paused containers](https://github.com/microsoft/vscode-containers/issues/128) | 4 | 2019-08-08 | 2025-06-03 |
| hashicorp/terraform-cdk | TypeScript | [Rename the help file when running `cdk init` to markdown and/or have a .txt extension to the help file](https://github.com/hashicorp/terraform-cdk/issues/1315) | 4 | 2021-11-17 | 2023-06-02 |
| freeCodeCamp/chapter | TypeScript | [Consolidate email templates](https://github.com/freeCodeCamp/chapter/issues/2071) | 4 | 2022-12-08 | 2023-04-30 |
| cncf/techdocs | TypeScript | [Record account owners for websites: Google analytics & CSE, Netlify, DNS](https://github.com/cncf/techdocs/issues/110) | 4 | 2022-05-23 | 2026-11-24 |
| huggingface/chat-ui | TypeScript | [System prompt not taken into account when web browsing.](https://github.com/huggingface/chat-ui/issues/1159) | 5 | 2024-05-22 | 2026-10-22 |
| microsoft/SandDance | TypeScript | [Ability to choose easing curve](https://github.com/microsoft/SandDance/issues/130) | 5 | 2019-10-29 | 2020-04-20 |
| microsoft/SandDance | TypeScript | [VsCode Feature request : Add a "reload data" button](https://github.com/microsoft/SandDance/issues/114) | 5 | 2019-10-14 | 2020-05-21 |
| hashicorp/terraform-cdk | TypeScript | [Provide Common Temporary Directory ](https://github.com/hashicorp/terraform-cdk/issues/824) | 5 | 2021-07-08 | 2023-02-28 |
| cncf/techdocs | TypeScript | [Complete gRPC.io domain ownership transfer to LF](https://github.com/cncf/techdocs/issues/151) | 5 | 2022-11-01 | 2026-11-18 |
| microsoft/vscode-python-debugger | TypeScript | [Add more activation events for the python debugger extension](https://github.com/microsoft/vscode-python-debugger/issues/203) | 6 | 2024-02-07 | 2026-11-10 |
| microsoft/devicescript | TypeScript | [string.toFixed](https://github.com/microsoft/devicescript/issues/273) | 6 | 2023-03-25 | 2023-11-01 |
| microsoft/SandDance | TypeScript | [Limit zoom level](https://github.com/microsoft/SandDance/issues/268) | 6 | 2020-08-07 | 2020-08-14 |
| microsoft/webperftoolbar | TypeScript | [aXe violation: "Content should be contained in a landmark region"](https://github.com/microsoft/webperftoolbar/issues/23) | 6 | 2018-06-25 | 2018-10-14 |
| microsoft/teams.ts | TypeScript | [Automatically parse feedback value](https://github.com/microsoft/teams.ts/issues/184) | 7 | 2025-04-26 | 2026-05-15 |
| microsoft/vscode-pull-request-github | TypeScript | [Option to *not* close file marked as viewed via keybinding](https://github.com/microsoft/vscode-pull-request-github/issues/5092) | 7 | 2023-07-20 | 2026-07-16 |
| microsoft/language-server-protocol | TypeScript | [[Feature] ServerInfo request](https://github.com/microsoft/language-server-protocol/issues/558) | 7 | 2018-08-28 | 2020-11-12 |
| microsoft/devicescript | TypeScript | [Number functions](https://github.com/microsoft/devicescript/issues/499) | 8 | 2023-06-23 | 2024-01-24 |
| microsoft/SandDance | TypeScript | [BUG: Chart Settings -> Tools -> Show Vega spec -> Open Vega Editor does nothing in vscode](https://github.com/microsoft/SandDance/issues/153) | 9 | 2019-12-15 | 2020-10-15 |
| hashicorp/terraform-cdk | TypeScript | [More examples using inheritance in Python for CDKTF](https://github.com/hashicorp/terraform-cdk/issues/432) | 9 | 2020-11-18 | 2023-01-10 |
| layer5io/sistent | TypeScript | [[Docs] update readme to include instructions to use npm link](https://github.com/layer5io/sistent/issues/999) | 10 | 2025-04-15 | 2026-11-28 |
| microsoft/SandDance | TypeScript | [Feature request : handling of comments](https://github.com/microsoft/SandDance/issues/245) | 11 | 2020-06-22 | 2023-08-30 |
| microsoft/vscode-languageserver-node | TypeScript | [Reference codeLens action not working](https://github.com/microsoft/vscode-languageserver-node/issues/495) | 12 | 2019-06-06 | 2023-11-17 |
| microsoft/vscode-python | TypeScript | [Add a command to restart the language server](https://github.com/microsoft/vscode-python/issues/22045) | 13 | 2023-08-24 | 2026-10-13 |
| microsoft/vscode-python | TypeScript | [Add short title to "Run Selection/Line in Python Terminal" command](https://github.com/microsoft/vscode-python/issues/22008) | 14 | 2023-09-16 | 2025-05-27 |
| layer5io/sistent | TypeScript | [[Feature] Add Support for Table Variants](https://github.com/layer5io/sistent/issues/992) | 15 | 2025-04-06 | 2026-12-03 |
| microsoft/vscode-python-debugger | TypeScript | [Unable to debug tests: Invalid message: Found duplicate in "env": PATH](https://github.com/microsoft/vscode-python-debugger/issues/261) | 17 | 2024-03-12 | 2026-11-28 |
| freeCodeCamp/chapter | TypeScript | [Good first issues](https://github.com/freeCodeCamp/chapter/issues/691) | 18 | 2021-08-18 | 2025-09-25 |
| microsoft/vscode-python | TypeScript | [Dispose orphaned progress notifications behind when using progress reporting in language servers](https://github.com/microsoft/vscode-python/issues/16750) | 22 | 2021-07-21 | 2025-03-21 |
| mattermost/mattermost | TypeScript | [Increase max height of the Find Channels modal](https://github.com/mattermost/mattermost/issues/21558) | 25 | 2022-10-31 | 2026-11-25 |
