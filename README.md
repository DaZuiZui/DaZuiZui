# DaZuiZui (Bryan Yang) · Apache SeaTunnel Committer

![Hong Kong’s Victoria Harbour at sunset, with a red-sailed junk and the city skyline](./assets/victoria-harbour.png)

I'm **Bryan Yang** ([@DaZuiZui](https://github.com/DaZuiZui)), a Chinese open-source developer based in Hong Kong and an [Apache SeaTunnel Committer](https://seatunnel.apache.org/). I'm a member of the [Apache-Taipei](https://github.com/opensource4you) and [Vue Vine](https://github.com/vue-vine) teams.

I work on distributed data pipelines, time-series query engines, and storage APIs across [Apache SeaTunnel](https://github.com/apache/seatunnel), [IoTDB](https://github.com/apache/iotdb), [TsFile](https://github.com/apache/tsfile), and [OpenDAL](https://github.com/apache/opendal). I also contribute to [Spring](https://github.com/spring-projects) data access and messaging libraries, [Vue.js Core](https://github.com/vuejs/core), and build tools such as [Vite](https://github.com/vitejs/vite) and [Rolldown](https://github.com/rolldown/rolldown).

我是 **DaZuiZui（Bryan Yang）**，常駐香港的中國開源開發者，現為 **[Apache SeaTunnel Committer](https://seatunnel.apache.org/)**，也是 [Apache-Taipei](https://github.com/opensource4you)（源來適你）和 [Vue Vine](https://github.com/vue-vine) 團隊成員。

我主要參與 [Apache SeaTunnel](https://github.com/apache/seatunnel)、[IoTDB](https://github.com/apache/iotdb)、[TsFile](https://github.com/apache/tsfile) 和 [OpenDAL](https://github.com/apache/opendal) 的開發，專注於分散式資料管線的容錯與恢復、時序查詢引擎及跨語言儲存介面。我也為 [Spring](https://github.com/spring-projects) 的資料存取與訊息處理模組、[Vue.js 核心](https://github.com/vuejs/core)及 [Vite](https://github.com/vitejs/vite)、[Rolldown](https://github.com/rolldown/rolldown) 等前端建置工具貢獻程式碼。

[bryanyang0225@gmail.com](mailto:bryanyang0225@gmail.com) · [GitHub @DaZuiZui](https://github.com/DaZuiZui) · [X @Dazui0225](https://x.com/Dazui0225)

## Open-source projects

### Apache

| Project | Role | What I work on |
| --- | --- | --- |
| [Apache SeaTunnel](https://github.com/apache/seatunnel) | **Committer** | Maintain Connector V2 and improve fault tolerance in the Zeta engine. Surface split assignment failures and align [checkpoint selection](https://github.com/apache/seatunnel/pull/14053) so job recovery resumes from consistent offsets. |
| [Apache IoTDB](https://github.com/apache/iotdb) | Contributor | Extend the SQL engine with [FFT spectral analysis](https://github.com/apache/iotdb/pull/18006) and LTTB downsampling. Improve numerical accuracy in time-series queries and preserve row limits in JDBC and time zones in Python. |
| [Apache TsFile](https://github.com/apache/tsfile) | Contributor | Build a [Spark DataSource V2 connector](https://github.com/apache/tsfile/pull/845) for batch reads and writes. Make C++ file finalization safe to retry after partial writes and preserve nulls in sparse Java queries. |
| [Apache OpenDAL](https://github.com/apache/opendal) | Contributor | Extend the C and Go bindings with version checks, conditional writes, and [versioned restores](https://github.com/apache/opendal/pull/10004) so applications can recover objects without overwriting concurrent updates. |
| [Apache Luovell](https://github.com/apache/luovell) | Contributor | Develop [per-sheet column mappings](https://github.com/apache/luovell/pull/1636) and horizontal template expansion for Excel exports. Preserve the first row and rebuild the reader schema when switching worksheets. |
| [Apache Asyncband](https://github.com/apache/asyncband) | Contributor | Test how Asyncband’s Rust [singleflight implementation](https://github.com/apache/asyncband/pull/547) routes results to waiting callers when work is replaced. Document how slow receivers create backpressure in bounded broadcast channels. |
| [Apache Commons Lang](https://github.com/apache/commons-lang) | Contributor | Refine the [duration pattern parser](https://github.com/apache/commons-lang/pull/1952) to preserve surrounding punctuation when optional fields are omitted. |

### Spring

| Project | Role | What I work on |
| --- | --- | --- |
| [Spring Data Commons](https://github.com/spring-projects/spring-data-commons) | Contributor | Align [hashing and equality](https://github.com/spring-projects/spring-data-commons/pull/3603) across `TypedSort` and `Sort` so equivalent sort specifications work interchangeably as map keys. |
| [Spring AMQP](https://github.com/spring-projects/spring-amqp) | Contributor | Preserve the distinction between unset and explicit zero values when [copying message properties](https://github.com/spring-projects/spring-amqp/pull/3991), so builders apply defaults correctly to content lengths and delivery tags. |
| [Spring Integration](https://github.com/spring-projects/spring-integration) | Contributor | Make [log level parsing](https://github.com/spring-projects/spring-integration/pull/12051) independent of the JVM locale and verify SpEL message transformations across Java DSL and XML configurations. |
| [Spring for Apache Kafka](https://github.com/spring-projects/spring-kafka) | Contributor | Improve [Kafka test matchers](https://github.com/spring-projects/spring-kafka/pull/5137) so keyless records and tombstones produce clear assertion failures. Update embedded broker examples for the current consumer API. |

### Frontend frameworks and build tools

| Project | Role | What I work on |
| --- | --- | --- |
| [Vue.js Core](https://github.com/vuejs/core) | Contributor | Refine slot compilation and prevent `KeepAlive` from [caching unmounted children](https://github.com/vuejs/core/pull/15291) inside nested `Suspense` boundaries. |
| [Vite](https://github.com/vitejs/vite) | Contributor | Prevent [false dependency cycles](https://github.com/vitejs/vite/pull/23009) during concurrent server-side rendering after hot updates, and include assets imported by Web Workers in the build manifest. |
| [Rolldown](https://github.com/rolldown/rolldown) | Contributor | Resolve a [watch mode deadlock](https://github.com/rolldown/rolldown/pull/9475) when an event handler closes its own watcher. Expose built-in plugin metadata for bundle analysis tools. |
| [Markstream Vue](https://github.com/Simon-He95/markstream-vue) | Contributor | Stabilize [scroll height](https://github.com/Simon-He95/markstream-vue/pull/714) as Markdown streams into the page and keep the parser from interpreting comparison operators as HTML tags. |

## Latest 15 merged pull requests

<!-- public-prs:start -->

**2026-12-24**

- [apache/opendal#9925](https://github.com/apache/opendal/pull/9925) · feat(bindings/c,go): expose WriteOptions.content\_language
- [apache/opendal#9924](https://github.com/apache/opendal/pull/9924) · feat(bindings/c,go): expose ListOptions.glob

**2026-12-23**

- [apache/seatunnel#14101](https://github.com/apache/seatunnel/pull/14101) · \[Fix\]\[Connector-V2\]\[MongoDB\] Reject incomplete primary keys before updates and deletes
- [apache/seatunnel#14165](https://github.com/apache/seatunnel/pull/14165) · \[Fix\]\[Connector-V2\] Preserve signed TINYINT values in the MongoDB sink
- [spring-projects/spring-integration#12046](https://github.com/spring-projects/spring-integration/pull/12046) · Fix incomplete SpEL expressions in transformer examples
- [spring-projects/spring-amqp#3987](https://github.com/spring-projects/spring-amqp/pull/3987) · Correct the JUnit extension and AMQP protocol names in the contributor guide
- [apache/seatunnel#14028](https://github.com/apache/seatunnel/pull/14028) · \[Fix\]\[Connector-V2\] Propagate Azure Cosmos DB source split assignment failures
- [apache/seatunnel#14034](https://github.com/apache/seatunnel/pull/14034) · \[Fix\]\[Connector-V2\] Propagate Paimon source split assignment failures
- [apache/iotdb#19751](https://github.com/apache/iotdb/pull/19751) · fix/lag-lead-ignore-nulls-zero-offset
- [apache/asyncband#547](https://github.com/apache/asyncband/pull/547) · test(singleflight): cover waiters across Group::forget
- [apache/asyncband#548](https://github.com/apache/asyncband/pull/548) · docs(broadcast): expose the slow receiver backpressure example
- [apache/iotdb#19747](https://github.com/apache/iotdb/pull/19747) · fix/python-dataframe-trailing-nuls
- [apache/iotdb#19745](https://github.com/apache/iotdb/pull/19745) · \[Python Client\] Honor the SQL TZ() clause when rendering TIMESTAMP results
- [apache/iotdb#19735](https://github.com/apache/iotdb/pull/19735) · Enforce JDBC Statement.setMaxRows across result blocks and pages
- [apache/tsfile#1278](https://github.com/apache/tsfile/pull/1278) · fix(cpp): preserve schema TAG order when writing reordered tablets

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
