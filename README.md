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

**2026-12-24**

- [apache/opendal#10007](https://github.com/apache/opendal/pull/10007) · fix(bindings/c,go): expose RenameOptions.if\_not\_exists for conditional renames
- [apache/opendal#10005](https://github.com/apache/opendal/pull/10005) · fix(bindings/c,go): expose concurrency when creating a deleter
- [apache/luovell#1614](https://github.com/apache/luovell/pull/1614) · Preserve the first row and reset the schema when switching worksheets
- [apache/opendal#10004](https://github.com/apache/opendal/pull/10004) · fix(bindings/c,go): expose versioned and conditional restore
- [apache/opendal#9997](https://github.com/apache/opendal/pull/9997) · fix(bindings/c,go): expose CopyOptions.if\_not\_changed
- [apache/opendal#9992](https://github.com/apache/opendal/pull/9992) · fix(bindings/c,go): expose DeleteOptions.if\_not\_changed
- [apache/opendal#9990](https://github.com/apache/opendal/pull/9990) · fix(bindings/c,go): expose WriteOptions.if\_not\_changed
- [apache/opendal#9991](https://github.com/apache/opendal/pull/9991) · fix(bindings/c,go): expose WriteOptions.expires for writes and writers
- [apache/opendal#9989](https://github.com/apache/opendal/pull/9989) · fix(bindings/c,go): expose CopyOptions user metadata
- [apache/luovell#1617](https://github.com/apache/luovell/pull/1617) · Count gaps in indexed XLSX columns when writing widths and filters
- [apache/opendal#9974](https://github.com/apache/opendal/pull/9974) · fix(bindings/c,go): expose missing DeleteOptions version conditions
- [apache/opendal#9976](https://github.com/apache/opendal/pull/9976) · fix(bindings/c,go): expose missing CopyOptions destination content headers
- [apache/opendal#9973](https://github.com/apache/opendal/pull/9973) · fix(bindings/c,go): expose missing DeleteOptions ETag conditions
- [apache/opendal#9975](https://github.com/apache/opendal/pull/9975) · fix(bindings/c,go): expose missing CopyOptions destination conditions
- [apache/opendal#9965](https://github.com/apache/opendal/pull/9965) · feat(bindings/c,go): expose ReaderOptions version conditions

<!-- Public PRs verified 2026-12 -->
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
