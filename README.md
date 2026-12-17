# DaZuiZui (Bryan Yang) · Apache SeaTunnel Committer

![Hong Kong’s Victoria Harbour at sunset, with a red-sailed junk and the city skyline](./assets/victoria-harbour.png)

I'm **Bryan Yang** ([@DaZuiZui](https://github.com/DaZuiZui)), an [Apache SeaTunnel Committer](https://seatunnel.apache.org/) and a Chinese open-source developer based in Hong Kong. I'm a member of the [Apache-Taipei](https://github.com/opensource4you) and [Vue Vine](https://github.com/vue-vine) teams. I also help maintain Apache IoTDB, Apache TsFile, Vue.js Core, Vite, and Markstream Vue.

我是 **DaZuiZui（Bryan Yang）**，常驻香港的中国开源开发者，现为 **Apache SeaTunnel 提交者（Committer）**。我是 Apache-Taipei（源來適你）和 Vue Vine 团队成员，也参与 Apache IoTDB、Apache TsFile、Vue.js Core、Vite 和 Markstream Vue 的维护。

[bryanyang0225@gmail.com](mailto:bryanyang0225@gmail.com) · [GitHub @DaZuiZui](https://github.com/DaZuiZui) · [X @Dazui0225](https://x.com/Dazui0225)

## Open-source projects

| Project | Role | What I work on |
| --- | --- | --- |
| [Apache SeaTunnel](https://github.com/apache/seatunnel) | **Committer** | Fix [IoTDB time partitioning](https://github.com/apache/seatunnel/pull/13855) so parallel reads cover each timestamp exactly once. Report split assignment failures in [InfluxDB](https://github.com/apache/seatunnel/pull/14027), [TDengine](https://github.com/apache/seatunnel/pull/14045), and [Easysearch](https://github.com/apache/seatunnel/pull/14051) so jobs can't silently skip data. |
| [Apache IoTDB](https://github.com/apache/iotdb) | Contributor | Extend the SQL engine with time-series functions and column aliases. Improve window queries and how JDBC and Python clients read results. |
| [Apache TsFile](https://github.com/apache/tsfile) | Contributor | Reduce memory use during index rebuilds in the C++ writer and improve row handling in the Python API. |
| [Vue.js Core](https://github.com/vuejs/core) | Contributor | Improve slot compilation and how the Vue runtime caches components with `KeepAlive` and `Suspense`. |
| [Vite](https://github.com/vitejs/vite) | Contributor | Refine dependency cycle detection in the module runner during concurrent server-side rendering. |
| [Rolldown](https://github.com/rolldown/rolldown) | Contributor | Work on built-in plugin metadata so build tools can explain what each plugin adds to a bundle. |
| [Markstream Vue](https://github.com/Simon-He95/markstream-vue) | Contributor | Improve streaming Markdown parsing and scroll stability as AI responses render. |

## Merged pull requests · Last 3 days

<!-- public-prs:start -->

**2026-12-17**

- [apache/seatunnel#14023](https://github.com/apache/seatunnel/pull/14023) · \[Fix\]\[Connector-V2\] Handle full Tablets in the IoTDBv2 table sink
- [apache/seatunnel#14027](https://github.com/apache/seatunnel/pull/14027) · \[Fix\]\[Connector-V2\] Propagate InfluxDB source split assignment failures
- [apache/seatunnel#14045](https://github.com/apache/seatunnel/pull/14045) · \[Fix\]\[Connector-V2\] Propagate TDengine source split assignment failures
- [apache/seatunnel#14051](https://github.com/apache/seatunnel/pull/14051) · \[Fix\]\[Connector-V2\] Propagate Easysearch source split assignment failures

**2026-12-16**

- [apache/tsfile#1244](https://github.com/apache/tsfile/pull/1244) · \[Python\] Fix Field accessors for datetime.date values
- [apache/iotdb#19662](https://github.com/apache/iotdb/pull/19662) · \[Python Client\] Preserve unread rows in DataFrames after has\_next()

**2026-12-15**

- [apache/tsfile#1222](https://github.com/apache/tsfile/pull/1222) · Fix C++ close retries after partial footer writes
- [apache/iotdb#19653](https://github.com/apache/iotdb/pull/19653) · fix/python-string-record-none
- [apache/iotdb#19650](https://github.com/apache/iotdb/pull/19650) · \[Java Client\] Preserve caller timestamps in single-device batch inserts
- [apache/iotdb#19645](https://github.com/apache/iotdb/pull/19645) · \[CLI\] Respect timestamp precision in custom time formats
- [apache/tsfile#1238](https://github.com/apache/tsfile/pull/1238) · \[Python\] Fix AttributeError in RowRecord.add\_field()
- [apache/seatunnel#13855](https://github.com/apache/seatunnel/pull/13855) · fix/iotdb-time-partition-bounds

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

我从初中开始自学编程，喜欢把想法做成能运行的产品。代码之外，我喜欢游戏和爬宠，梦想是去动物园当饲养员。

![谢谢来访 · Thanks for visiting](./assets/thanks.png)
