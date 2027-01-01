# DaZuiZui (Bryan Yang) · Apache SeaTunnel Committer

![Hong Kong’s Victoria Harbour at sunset, with a red-sailed junk and the city skyline](./assets/victoria-harbour.png)

I'm **Bryan Yang** ([@DaZuiZui](https://github.com/DaZuiZui)), a Chinese open-source developer based in Hong Kong and an [Apache SeaTunnel Committer](https://seatunnel.apache.org/). I'm a member of the [Apache-Taipei](https://github.com/opensource4you) and [Vue Vine](https://github.com/vue-vine) teams.

I work on distributed data pipelines, time-series query engines, and storage APIs across [Apache SeaTunnel](https://github.com/apache/seatunnel), [IoTDB](https://github.com/apache/iotdb), [TsFile](https://github.com/apache/tsfile), and [OpenDAL](https://github.com/apache/opendal). I also contribute to [Spring](https://github.com/spring-projects) data access and messaging libraries, [Vue.js Core](https://github.com/vuejs/core), and build tools such as [Vite](https://github.com/vitejs/vite) and [Rolldown](https://github.com/rolldown/rolldown).

我是 **DaZuiZui（Bryan Yang）**，常駐香港的中國開源開發者，現為 **[Apache SeaTunnel Committer](https://seatunnel.apache.org/)**，也是 [Apache-Taipei](https://github.com/opensource4you)（源來適你）和 [Vue Vine](https://github.com/vue-vine) 團隊成員。

我主要參與 [Apache SeaTunnel](https://github.com/apache/seatunnel)、[IoTDB](https://github.com/apache/iotdb)、[TsFile](https://github.com/apache/tsfile) 和 [OpenDAL](https://github.com/apache/opendal) 的開發，專注於分散式資料管線的容錯與恢復、時序查詢引擎及跨語言儲存介面。我也為 [Spring](https://github.com/spring-projects) 的資料存取與訊息處理模組、[Vue.js 核心](https://github.com/vuejs/core)及 [Vite](https://github.com/vitejs/vite)、[Rolldown](https://github.com/rolldown/rolldown) 等前端建置工具貢獻程式碼。

[bryanyang0225@gmail.com](mailto:bryanyang0225@gmail.com) · [GitHub @DaZuiZui](https://github.com/DaZuiZui) · [X @Dazui0225](https://x.com/Dazui0225)

## Open-source projects

### Apache

| Project | Role | Modules and responsibilities |
| --- | --- | --- |
| [Apache SeaTunnel](https://github.com/apache/seatunnel) | **Committer** | **Zeta execution engine and Connector V2** · Maintain data connectors and strengthen distributed fault tolerance across source partitioning, task execution, checkpoint coordination, and recovery. |
| [Apache IoTDB](https://github.com/apache/iotdb) | Contributor | **SQL engine and time-series analytics** · Develop spectral analysis and downsampling functions, refine window aggregation, and improve timestamp precision across the query engine and client APIs. |
| [Apache TsFile](https://github.com/apache/tsfile) | Contributor | **Storage engine and Spark integration** · Develop the Spark DataSource V2 connector, improve C++ index construction and write recovery, and preserve data fidelity across Java, C++, and Python. |
| [Apache OpenDAL](https://github.com/apache/opendal) | Contributor | **C and Go bindings** · Extend the native storage APIs with object versioning, conditional operations, and recovery controls that protect concurrent writes. |
| [Apache Luovell](https://github.com/apache/luovell) | Contributor | **Streaming spreadsheet I/O and document templates** · Develop worksheet-specific schemas, dynamic Excel exports, and template rendering for Excel and Word. |
| [Apache Asyncband](https://github.com/apache/asyncband) | Contributor | **Async Rust concurrency** · Test request coalescing and waiter isolation in `singleflight` and document backpressure in bounded broadcast channels. |

### Frontend frameworks and build tools

| Project | Role | Modules and responsibilities |
| --- | --- | --- |
| [Vue.js Core](https://github.com/vuejs/core) | Contributor | **Compiler and runtime** · Refine slot compilation, component lifecycle handling, and caching across `KeepAlive` and `Suspense` boundaries. |
| [Vite](https://github.com/vitejs/vite) | Contributor | **Module runner and asset pipeline** · Improve dependency cycle detection during concurrent server-side rendering and track web worker assets in build manifests. |
| [Rolldown](https://github.com/rolldown/rolldown) | Contributor | **Build orchestration and plugin metadata** · Improve watcher shutdown under asynchronous callbacks and expose built-in plugin details for bundle analysis. |
| [Markstream Vue](https://github.com/Simon-He95/markstream-vue) | Contributor | **Streaming Markdown rendering** · Improve incremental parsing and stabilize scrolling as new content arrives. |

## Latest 15 merged pull requests

<!-- public-prs:start -->

**2027-01-01**

- [apache/luovell#1656](https://github.com/apache/luovell/pull/1656) · Leave Excel template cells blank for null and DBNull values
- [apache/luovell#1701](https://github.com/apache/luovell/pull/1701) · Trim column names before grouping duplicate headers on import
- [apache/magpie#3660](https://github.com/apache/magpie/pull/3660) · feat(bitbucket): filter open pull requests and sort by last update
- [apache/magpie#3672](https://github.com/apache/magpie/pull/3672) · fix(adversarial-review): merge native Windows and Git paths
- [apache/magpie#3671](https://github.com/apache/magpie/pull/3671) · fix(dev): use forward slashes when rewriting symlink links on Windows
- [apache/magpie#3651](https://github.com/apache/magpie/pull/3651) · feat(bitbucket): look up a Cloud pipeline run by UUID

**2026-12-31**

- [apache/luovell#1634](https://github.com/apache/luovell/pull/1634) · \[Word\] Size MiniWord pictures from image headers by default
- [apache/luovell#1654](https://github.com/apache/luovell/pull/1654) · Preserve run formatting in MiniWord foreach loops
- [apache/luovell#1706](https://github.com/apache/luovell/pull/1706) · Copy the workbook when saving to a new destination without edits
- [apache/luovell#1708](https://github.com/apache/luovell/pull/1708) · Preserve numeric values with OpenXmlCellValue.NumberFormat
- [apache/luovell#1705](https://github.com/apache/luovell/pull/1705) · Preserve the DataReader schema for header-only CSV files
- [apache/shenyu-website#1221](https://github.com/apache/shenyu-website/pull/1221) · \[ISSUE #1140\] Localize the versions page and remove stale zh translation IDs.
- [apache/shenyu-website#1222](https://github.com/apache/shenyu-website/pull/1222) · \[ISSUE #1160\] Document database checks and rollback for 2.7.2
- [apache/shenyu-website#1220](https://github.com/apache/shenyu-website/pull/1220) · \[ISSUE #1133\] Fix broken links in the 2.7.1 documentation snapshot
- [apache/shenyu-website#1225](https://github.com/apache/shenyu-website/pull/1225) · \[ISSUE #1165\] Document AI Proxy protocol routing, timeouts and replay policies

<!-- Public PRs verified 2027-01 -->
<!-- public-prs:end -->

[View all merged pull requests by DaZuiZui →](https://github.com/search?q=author%3ADaZuiZui+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests)

## Tech stack

<img width="560" src="https://skillicons.dev/icons?i=java,spring,vue,ts,js,vite,python,go,mysql,redis,docker,git,linux" alt="Java, Spring, Vue, TypeScript, JavaScript, Vite, Python, Go, MySQL, Redis, Docker, Git, Linux" />

- **Backend and data** · Java, Spring Boot, Spring Cloud, Python, Go, MySQL, Redis
- **Frontend** · Vue, TypeScript, JavaScript, Vite
- **Development tools** · Docker, Git, Linux

## Beyond code

I started teaching myself to code in junior high school. I speak Chinese and English, know a little Japanese, and am learning Cantonese.

我從初中開始自學編程，喜歡把想法做成能運行的產品。代碼之外，我喜歡遊戲和爬寵，夢想是去動物園當飼養員。

## 2026 year in review

Thanks for taking the time to get to know me! If you like me so far, I’d love for you to read [my 2026 year in review](https://dazui.dev/demo/year/2026/).

<h3 align="center">
  Like what I do or want to support me?<br>
  ❤️ <a href="https://github.com/DaZuiZui">Follow me on GitHub!</a>
</h3>

![謝謝來訪 · Thanks for visiting](./assets/thanks.png)
