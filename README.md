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

**2026-12-29**

- [DaZuiZui/ZuiBlog2#13](https://github.com/DaZuiZui/ZuiBlog2/pull/13) · 更新个人简历，展示 60 个仓库的开源贡献与工程成果，增加 AI 可读资料
- [apache/shenyu-dashboard#863](https://github.com/apache/shenyu-dashboard/pull/863) · fix(pagination): reload the last available page after deletion (item 25)
- [apache/shenyu-dashboard#862](https://github.com/apache/shenyu-dashboard/pull/862) · fix(selector): remove the selected Dubbo upstream (item 17)
- [apache/shenyu-dashboard#861](https://github.com/apache/shenyu-dashboard/pull/861) · fix(discovery): use namespace plugin actions for TCP controls (item 15)
- [apache/shenyu-dashboard#859](https://github.com/apache/shenyu-dashboard/pull/859) · fix(rule): preserve settings missing from the structured editor (item 13)
- [apache/shenyu-dashboard#858](https://github.com/apache/shenyu-dashboard/pull/858) · fix(rule): keep rule results tied to the active selector (item 11)
- [apache/opendal#10509](https://github.com/apache/opendal/pull/10509) · feat(bindings/cpp)!: expose full-file checksums on Metadata
- [apache/shenyu-dashboard#857](https://github.com/apache/shenyu-dashboard/pull/857) · fix(mcp): validate requestConfig and keep malformed tools editable (item 23)
- [apache/shenyu-dashboard#856](https://github.com/apache/shenyu-dashboard/pull/856) · fix(document): restore saved Query parameters in API Debug (item 4)
- [apache/shenyu-dashboard#855](https://github.com/apache/shenyu-dashboard/pull/855) · fix(selector): protect Dubbo upstreams until fields load (item 18)
- [apache/opendal#10508](https://github.com/apache/opendal/pull/10508) · feat(bindings/dotnet)!: expose write checksum intents on WriteOptions
- [apache/shenyu-dashboard#854](https://github.com/apache/shenyu-dashboard/pull/854) · fix(mcp): preserve unfinished JSON drafts when switching edit modes (item 22)
- [apache/shenyu-dashboard#853](https://github.com/apache/shenyu-dashboard/pull/853) · fix(dict): refresh cached dictionary entries after writes (item 2)
- [apache/shenyu-dashboard#852](https://github.com/apache/shenyu-dashboard/pull/852) · fix(metadata): keep the latest search results when responses arrive out of order (item 3)
- [apache/opendal#10507](https://github.com/apache/opendal/pull/10507) · perf(core): let Wasm builds drop URL parsing for literal service schemes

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
