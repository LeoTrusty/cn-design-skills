# sources-zh — cn-mobile distill raw sources

> Auto-harvested via kimi-webbridge. 144 pages. Blog/interview = raw material, not authority.

## 1. 致Android开发工程师：过了笔试，千万别栽在自己最擅长得技术面试上——70道Android技术面试题分享前言 想进一 - 掘金

- URL: https://juejin.cn/post/7004440021214167076
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-observability`
- Headings: 首次登录 / 注册免费领取; 致Android开发工程师：过了笔试，千万别栽在自己最擅长得技术面试上——70道Android技术面试题分享; 前言; 正文[技术面试题]; 1、Activity生命周期？; 2、Service生命周期？; 3、Activity的启动过程（不要回答生命周期）; 4、Broadcast注册方式与区别
- Excerpt: 致Android开发工程师：过了笔试，千万别栽在自己最擅长得技术面试上——70道Android技术面试题分享 laopi_hx 2021-09-05 3,024 阅读12分钟 关注 前言 想进一线互联网大企业，辛辛苦苦获得了面试机会，过了笔试，然后却在自己最擅长的技术面试中败北；实在可惜，也有点不值，对自己的辛苦付出不值。那么今天笔者就给大家分享Android70道技术面试题，帮你绕过那些技术面的坑！ 为了能够在面试回答中优雅而不失体面回答面试考点，本文借鉴了不同平台对知识点的描述。 如有侵权请联系我 文章的不足和错误请指正，好的建议也不要吝啬，我都会采纳并更正 正文[技术面试题] 1、Activity生命周期？ onCreate() -> onStart() -> onResume() -> onPause() -> onStop() -> onDetroy() 2、Service生命周期？ service 启动方式有两种，一种是通过startService()方式进行启动，另一种是通过bindService()方式进行启动。不同的启动方式他们的生命周期是不一样. 通过startSe…

## 2. iOS Webview 离线加载调研与实践背景 Webview 在客户端的使用场景越来越多，离线加载能节约网络加载耗时， - 掘金

- URL: https://juejin.cn/post/7352387571087032360
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-observability`, `cn-mobile-feature-flags`, `cn-mobile-error-ux`
- Headings: 首次登录 / 注册免费领取; iOS Webview 离线加载调研与实践; 背景; 方案选择; 代码实现; 1.  hook handlesURLScheme方法; 2.  创建 WKURLSchemeHandler; 3.  设置webviewConfiguration
- Excerpt: iOS Webview 离线加载调研与实践 哆拉A梦 2024-03-31 12,940 阅读4分钟 关注 背景 Webview 在客户端的使用场景越来越多，离线加载能节约网络加载耗时，提升用户体验。随着内部安卓端离线加载落地（《Android 离线加载落地》），iOS 端也进行了相关前期可行性和方案的调研 方案选择 目前主流的离线包的请求拦截方案有两种: 通过NSURLProtocol实现, 注册scheme拦截 WKURLSchemeHandler实现, 自定义sheme拦截 由于 NSURLProtocol 拦截会存在 Post 请求丢失 body 的问题，而且拦截范围是全局的，风险性更大，因此 WKURLSchemeHandler 相较之下会是更好的选择，下文的讨论也是针对 WKURLSchemeHandler 的实现和坑点 代码实现 WKURLSchemeHandler 是 iOS 11 后提供给开发者支持加载自定义协议资源的接口，如果需要支持 scheme 为 http 或 https请求的数据管理则需要 hook WKWebView 的 handlesURLScheme:…

## 3. 基于 Android Architecture Components 的 MVVM 浅析深入了解还需多看文档和源码。 A - 掘金

- URL: https://juejin.cn/post/6844903826995036173
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-observability`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; 基于 Android Architecture Components 的 MVVM 浅析; 0、前言; 1、简介; 1.1、AAC 是什么; 1.2、AAC 与 MVVM; 2、基于 AAC 的 MVVM 简单用法; 2.1、LiveData
- Excerpt: 基于 Android Architecture Components 的 MVVM 浅析 逗比的狼 2019-04-20 3,497 阅读20分钟 关注 0、前言 官方文档永远是最好的学习资料： Android Jectpack Android Jetpack: LiveData 和 Lifecycle 介绍 | 中文教学视频 Android Jetpack - ViewModel | 中文教学视频 Android Jetpack Room | 中文教学视频 深入了解还需多看文档和源码。 1、简介 1.1、AAC 是什么 AAC (Android Architecture Components) 是谷歌推出的一套包含在 Jetpack 中的，帮助我们构建稳健、可测试且易维护应用的组件库，主要包括 Lifecycle、LiveData、ViewModel、Room、WorkManager 等一系列好用的工具。注意，AAC 并不是一种新的架构，只是一套和架构相关的工具，可以帮助你更加简单高效的构建你想要的架构。 1.2、AAC 与 MVVM MVC (Model-View-Controll…

## 4. Android开发之MVVM模式实践（一）：ViewModel的封装本文发布于去年下半年，在发布两篇系列文章后未再更新后 - 掘金

- URL: https://juejin.cn/post/6948302891836768292
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`
- Headings: 首次登录 / 注册免费领取; Android开发之MVVM模式实践（一）：ViewModel的封装; 前言; 推荐; 架构境况; 一、初识ViewModel; 二、给ViewModel添加页面的生命周期函数; 常见的生命周期实现方法
- Excerpt: Android开发之MVVM模式实践（一）：ViewModel的封装 码途有道 2021-04-07 3,409 阅读9分钟 关注 前言 本文发布于去年下半年，在发布两篇系列文章后未再更新后续系列。期间虽然收到多位读者催更，但因工作原因以及去年自我学习驱动在Python上，未再做更新。在此感谢各位同学的关注同时对断更表示抱歉。本系列文章将在今后两周内正常更新完毕，同时将重新更新包括本篇在内已经发布的系列文章，提升阅读体验。本系列文章涉及知识点主要为ViewModel、LiveData、DataBinding以及Kotlin的协程，欢迎各位同学关注。 推荐 文章将率先在公众号「码途有道」上发布，如果本文对你有帮助，就关注一下吧！ 架构境况 目前Android开发中，常用的几种项目架构模式分别是MVC、MVP和MVVM。当然根据项目的体量和业务的不同，可能还会对这几种模式进行融合，产生其他变种模式，这个我们暂且不谈。我们本篇的主角是近两年越来越受欢迎的MVVM，主要依托于Google的推出的Jetpack全家桶实现。 一、初识ViewModel ViewModel是Jetpack全家桶中的…

## 5. Android 离线加载落地Android WebView离线加载落地的一些思路，本文介绍我们实现落地的一些流程实现，分 - 掘金

- URL: https://juejin.cn/post/7349880999260553253
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-remote-state`, `cn-mobile-security`, `cn-mobile-feature-flags`
- Headings: 首次登录 / 注册免费领取; Android 离线加载落地; Android 离线加载落地; 前言; 预创建和复用; 代理请求; 离线加载; 如何落地？
- Excerpt: Android 离线加载落地 哆拉A梦 2024-03-25 3,636 阅读5分钟 专栏： 37手游移动客户端团队-Android专栏 关注 Android 离线加载落地 作者简介：Serpit，Android开发工程师，2023年加入37手游技术部，目前负责国内游戏发行 Android SDK 开发。 前言 在使用WebView时，会有一个老生常谈的话题——“WebView加载优化”。那WebView加载优化，一般有几个方向： WebView的预创建和复用 WebView代理请求 WebView的离线加载 这里简单科普一下这几个优化方向（大佬可以直接忽略～～） 预创建和复用 预创建和复用，见名知意，就是可以提前缓存一些WebView。这是因为，在WebView创建的时候，会需要一点时间，所以，为了节省这部分的时间，可以提前实例化WebView。这里可以使用缓存池来实现～ 代理请求 代理请求，该方案是接管WebView的一些请求，帮助前端页面做请求，然后通过与前端的交互，将数据带回给前端页面。那，为什么要这么做呢？那也是“抢跑”，提前在跳转/其他时机的时候，同时做一些网络请求，将业务…

## 6. 2025Flutter(安卓)面试题详解flutter（android）面试笔记--flutter（android）面试 - 掘金

- URL: https://juejin.cn/post/7511651717001199670
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`
- Headings: 首次登录 / 注册免费领取; 2025Flutter(安卓)面试题详解; Flutter; Android
- Excerpt: 2025Flutter(安卓)面试题详解 jianleepb 2025-06-04 4,248 阅读18分钟 关注 Flutter 介绍下Flutter的架构 由上图可知，Flutter框架自上而下分为Framework、Engine、Embedder三层。 Framework（框架）使用Dart语言编写，包含了基础组件、布局、动画、手势等功能。提供了丰富的 Widget（组件） ，用于构建用户界面。负责处理渲染、布局、事件处理等逻辑。 Engine（引擎） 用 C++ 实现的底层引擎。提供图形渲染 Skia 引擎、文本排版、事件处理、插件架构等核心功能。负责将 Framework 层构建的界面转换为实际的像素显示。 Embedder（嵌入）属于特定平台的嵌入层。负责将 Flutter 引擎嵌入到不同的平台（如 Android、iOS、Web 等）中，并处理与平台相关的交互，如与原生系统的通信、窗口管理等。 Flutter 和其他跨平台方案的本质区别 React Native 之类的框架，只是通过 JavaScript 虚拟机扩展调用系统组件，由 Android 和 iOS 系统进行组…

## 7. MVC MVP与MVVM对比分析对于Android面试必问的架构问题，MVC MVP与MVVM，本文进行了简单的对比分析 - 掘金

- URL: https://juejin.cn/post/6962086704358522910
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; MVC MVP与MVVM对比分析; MVC MVP与MVVM; MVC; MVP; MVVM; 架构模式对比
- Excerpt: MVC MVP与MVVM对比分析 大师傅姑爷 2021-05-14 2,905 阅读8分钟 关注 MVC MVP与MVVM MVC Model-View-Controller，模型-视图-控制器，是一种典型的三层软件体系架构，在这种分层的设计思想下，软件展示界面与逻辑分离，可以极大地提高代码的可读性与可维护性。 M：model， 模型，负责数据处理，包括网络数据和持久化数据的获取、加工等，在Android中典型的实现一般为数据结构的定义类； V：view，视图，负责界面绘制、展示数据以及用户交互等，在Android中典型的实现一般是activity和fragment等； C：controler，控制器，负责处理业务逻辑等。 在标准的MVC架构中，Controller和View都依赖于Model。MVC架构通过Controller来更新数据，通过View展示数据。 根据Model（模型）层的被动与主动，可将MVC分为被动模式和主动模式。被动模式下，Model不会主动将变化通知到View进行更新，而是由Controller通知View，Model变化了需要进行更新，而且只有Controll…

## 8. 【Android性能优化面试题】冷启动、热启动的概念冷启动、热启动的概念（酷我音乐） 这道题想考察什么？ 是否了解冷启动 - 掘金

- URL: https://juejin.cn/post/7294555030726819867
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-observability`
- Headings: 首次登录 / 注册免费领取; 【Android性能优化面试题】冷启动、热启动的概念; 冷启动、热启动的概念（酷我音乐）; 这道题想考察什么？; 考察的知识点; 考生应该如何回答
- Excerpt: 【Android性能优化面试题】冷启动、热启动的概念 前小小 2023-10-28 426 阅读6分钟 关注 冷启动、热启动的概念（酷我音乐） 这道题想考察什么？ 是否了解冷启动、热启动的概念与真实场景使用，是否熟悉冷启动、热启动的本质区别？ 考察的知识点 冷启动、热启动的概念在项目中使用与基本知识 考生应该如何回答 应用的启动方式有哪些 通常来说，启动方式分为两种：冷启动和热启动。 第一种：冷启动：当启动应用时，后台没有该应用的进程，这时系统会重新创建一个新的进程分配给该应用，这个启动方式就是冷启动。 第二种：热启动：当启动应用时，后台已有该应用的进程（例：按back键、home键，应用虽然会退出，但是该应用的进程是依然会保留在后台，可进入任务列表查看），所以在已有进程的情况下，这种启动会从已有的进程中来启动应用，这个方式叫热启动。 前面冷启动和热启动的特点是： apl 代码解读复制代码第一种、冷启动：冷启动因为系统会重新创建一个新的进程分配给它，所以会先创建和初始化Application类，再创建和初始化MainActivity类（包括一系列的测量、布局、绘制），最后显示在界面上。…

## 9. Flutter最全面试题大全_flutter 面试题在理解这些问题之前，建议看一下Flutter架构原理，如下链接： h - 掘金

- URL: https://juejin.cn/post/7414734094662008895
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`
- Headings: 首次登录 / 注册免费领取; Flutter最全面试题大全_flutter 面试题; 一. 有个Text节点，由于文字内容过多，发生了溢出错误，该如何解决？; 二.Widget、Element、RenderObject三者之间的关系？; 三.什么是有状态（Stateful）和无状态（Stateless）Widget？它们之间有什么区别？; 四.Flutter中的路由是什么？如何导航到新的页面？; 五.什么是Flutter的状态管理？有哪些状态管理库可用？; 六.请解释Flutter的Widget生命周期
- Excerpt: Flutter最全面试题大全_flutter 面试题 用户321207420452 2024-09-15 2,391 阅读8分钟 关注 在理解这些问题之前，建议看一下Flutter架构原理，如下链接： blog.csdn.net/wang\_yong\… 目录 一. 有个Text节点，由于文字内容过多，发生了溢出错误，该如何解决？ 二.Widget、Element、RenderObject三者之间的关系？ 三.什么是有状态（Stateful）和无状态（Stateless）Widget？它们之间有什么区别？ 四.Flutter中的路由是什么？如何导航到新的页面？ 五.什么是Flutter的状态管理？有哪些状态管理库可用？ 六.请解释Flutter的Widget生命周期 七.什么是Flutter的Key？它们的作用是什么？ 八.Dart是单线程模型，如何运行的？ 九.var、final、const、late介绍 十.Future，Steam，async，await 区别和原理？ 十一.空检查问题 十二.InheritedWidget如何实现共享的 十三.Flutter如何支持原生View的…

## 10. 5个Android架构面试题面试题目1：解释MVC、MVP和MVVM架构模式的区别和适用场景。 解答： MVC、MVP和 - 掘金

- URL: https://juejin.cn/post/7434561609786458150
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-observability`, `cn-mobile-scaling-evolution`
- Headings: 首次登录 / 注册免费领取; 5个Android架构面试题; 面试题目1：解释MVC、MVP和MVVM架构模式的区别和适用场景。; 面试题目2：在Android中，如何实现一个高效的图片加载库？; 面试题目3：如何优化Android应用的内存使用？; 面试题目4：解释Android中的组件化开发及其优势。; 面试题目5：如何优化Android应用的启动速度？
- Excerpt: 5个Android架构面试题 AntDream 2024-11-08 894 阅读4分钟 专栏： Android面试锦集 关注 本文首发于公众号“AntDream”，欢迎微信搜索“AntDream”或扫描文章底部二维码关注，和我一起每天进步一点点 面试题目1：解释MVC、MVP和MVVM架构模式的区别和适用场景。 解答： MVC、MVP和MVVM是三种不同的架构模式，它们用于组织代码，使应用程序更易于管理和维护。 MVC（Model-View-Controller）： Model：负责数据和业务逻辑。 View：负责显示数据（用户界面）。 Controller：作为Model和View之间的中介，处理用户输入并更新View。 适用场景：适用于简单的应用程序，或者在需要紧密控制用户界面时。 MVP（Model-View-Presenter）： Model：与MVC中的Model相同。 View：定义界面的接口，不包含任何逻辑。 Presenter：包含业务逻辑，从Model获取数据并更新View。 适用场景：适用于需要清晰分离界面和逻辑的应用程序，便于单元测试。 MVVM（Model-V…

## 11. iOS2025年面试汇总iOS 面试题汇总 (2025-2026) 目录 一、Swift 核心基础 二、内存管理 (AR - 掘金

- URL: https://juejin.cn/post/7613952702034018313
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-security`, `cn-mobile-observability`
- Headings: 首次登录 / 注册免费领取; iOS2025年面试汇总; iOS 面试题汇总 (2025-2026); 目录; 一、Swift 核心基础; 二、内存管理 (ARC); 三、Swift 进阶; 四、函数式编程
- Excerpt: iOS2025年面试汇总 Mikebanana 2026-03-07 1,673 阅读5分钟 关注 iOS 面试题汇总 (2025-2026) 整理来源：GitHub 热门面试题仓库 + 2025-2026 年趋势分析 目录 一、Swift 核心基础 二、内存管理 (ARC) 三、Swift 进阶 四、函数式编程 五、并发编程 (重点!) 六、架构设计 七、UIKit & SwiftUI 八、Networking & Data 九、算法 Coding 题 十、2025-2026 面试重点趋势 一、Swift 核心基础 1. let vs var 的区别？ 答案： let 声明常量，不可修改 var 声明变量，可以修改 swift 代码解读复制代码 let constant = "Cannot change" // 编译错误 var variable = "Can change" variable = "Changed!" // OK **追问： ** let 修饰的类实例，可以修改其属性吗？ 可以，let 修饰的是引用不可变，不是对象内部属性不可变 2. struct vs class…

## 12. 面试官：你有用过Flutter吗? Flutter架构是怎样，为什么比其他如ReactNative好 - 知乎

- URL: https://zhuanlan.zhihu.com/p/143282524
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-scaling-evolution`
- Headings: 面试官：你有用过Flutter吗? Flutter架构是怎样，为什么比其他如ReactNative好; 1.0 框架架构; 反观Flutter; 1.1 Flutter三层架构; 1.2 、万物皆widget; 1.3 绘图基本原理; 1.4 Flutter面试会出现的几个问题; 1.4.1 为什么使用 Dart？能说说其中的原因吗
- Excerpt: ​直答82消息99+私信创作中心面试官：你有用过Flutter吗? Flutter架构是怎样，为什么比其他如ReactNative好首发于Android分享圈面试官：你有用过Flutter吗? Flutter架构是怎样，为什么比其他如ReactNative好Android架构之路阿里P7级教程，大厂面试资料 Android架构学习大神​关注他收录于 · Android分享圈12 人赞同了该文章面试官: 你有用过Flutter吗? Flutter架构是怎么样，为什么会比其他如ReactNative好心理分析： 面试官所在的项目是用Flutter 开发的，或者正在转Flutter这种技术。如果你不会，面试官在第一眼会认为后面来应聘的人或许会、为了杜绝这种情况发生，你一定要说以前研究过，写过相关代码。其实”有用过Flutter“对大多数求职只是 会与不会 的问题。这不是面试官 想了解的。面试官的重点 你了解的有多深。接下来，会问你他的原理 你是怎么看。 它的优缺点。为什么比其他的好。从原理层来解析。这才是最难的。这篇文章 从原理层说明他们的区别求职者: 应该做好被虐的准备。如果看了这篇文章，…

## 13. IOS常见面试题整理-架构+设计模式篇常见问题 一，项目架构 1.MVC、MVP、MVVM模式 MVC（Model、Vi - 掘金

- URL: https://juejin.cn/post/6970124202590355469
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-remote-state`
- Headings: 首次登录 / 注册免费领取; IOS常见面试题整理-架构+设计模式篇; 常见问题; 一，项目架构; 二，设计模式
- Excerpt: IOS常见面试题整理-架构+设计模式篇 莫欺少年穷007 2021-06-05 3,121 阅读9分钟 专栏： IOS面试题整理 关注 常见问题 一，项目架构 1.MVC、MVP、MVVM模式 MVC（Model、View、Controller） MVC是比较直观的架构模式，最核心的就是通过Controller层来进行调控，首先看一下官方提供的MVC示意图： Model和View永远不能相互通信，只能通过Controller传递 Controller可以直接与Model对话（读写调用Model），Model通过NOtification和KVO机制与Controller间接通信 Controller可以直接与View对话，通过IBoutlet直接操作View，IBoutlet直接对应View的控件（例如创建一个Button：需声明一个 IBOutlet UIButton * btn），View通过action向Controller报告时间的发生(用户点击了按钮)。Controller是View的直接数据源 优点：对于混乱的项目组织方式，有了一个明确的组织方式。通过Controller来掌…

## 14. 「8年老 Android 开发」最全最新 Android 面试题系列全家桶(带答案)这些面试题主要是针对1-5年左右的A - 掘金

- URL: https://juejin.cn/post/7165487434866622477
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-scaling-evolution`
- Headings: 首次登录 / 注册免费领取; 「8年老 Android 开发」最全最新 Android 面试题系列全家桶(带答案); 初级面试题：; 中级面试题：; 高级面试题：; 终极一问：什么是操作系统？
- Excerpt: 「8年老 Android 开发」最全最新 Android 面试题系列全家桶(带答案) 鸿蒙开发小丁 2022-11-13 11,699 阅读7分钟 关注 下面跟大家分享的这些面试题都是互联网大厂真实流出的面试内容，每个问题都附带完整详细的答案，不像网上的那些资料三教九流有的甚至还没答案，这些面试题我也是经过日积月累才整理出来的精品资料。 这些面试题主要是针对1-5年左右的Android开发程序员提升的，不管是传统行业还是互联网行业，掌握这些技术基本都能拿到一个不错的薪资，希望对大家有所帮助。 2022 面试指南汇总： 第一篇面试指南在这: 2022 大厂 Android 高级面试指南（一） 第二篇面试指南在这: 2022 大厂 Android 高级面试指南（二） 第三篇面试指南在这: 2022 大厂 Android 高级面试指南（三） 第四篇面试指南在这: 2022 大厂 Android 高级面试指南（四） 第五篇面试指南在这: 2022 大厂 Android 高级面试指南（五） 第六篇面试指南在这: 2022 大厂 Android 高级面试指南（六） 第七篇面试指南在这: 2022 …

## 15. 前端加速利器【离线包】B站的离线包技术方案与大部分互联网公司实现的方案在底层逻辑上是一致的，都实现了基础的资源下发和拦截 - 掘金

- URL: https://juejin.cn/post/7370980422900580367
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-observability`, `cn-mobile-feature-flags`
- Headings: 首次登录 / 注册免费领取; 前端加速利器【离线包】; 摘要; 页面加载速度的瓶颈分析; 离线包技术方案简介; 代码资源的准备; 离线包的下发机制; 常规发布
- Excerpt: 前端加速利器【离线包】 哔哩哔哩技术 2024-05-21 3,755 阅读36分钟 关注 摘要 H5页面给人的感觉通常是开发成本低、迭代速度快但使用体验不佳。其中最容易被用户感知的体验问题就是首屏速度，由于H5页面的所有资源都需要实时从网络上下载，提升这些资源的加载速度就可以明显提升首屏速度。我们通常将提前下发资源到App，并在打开H5页面时使用预载资源加速访问的技术称为“离线包”。 B站的离线包技术方案与大部分互联网公司实现的方案在底层逻辑上是一致的，都实现了基础的资源下发和拦截匹配机制。但在此基础上我们也有一些创新，例如页面快照技术、AB实验能力，同时也做了很多优化，包括用扫码调试降低调试成本、版本快速收敛、预约定时错峰发布等。目前我们的离线包技术已经接入183个项目，覆盖12个业务线，在公司内被广泛使用。 页面加载速度的瓶颈分析 当我们用工具分析一个典型H5活动页（2024纪录片开放周）时，可以发现一个页面的速度瓶颈主要在这些方面： HTML请求 通常按照HTML是否动态生成，将其分为SSR（服务器端渲染）和CSR（客户端渲染）页面。 SSR受服务器负载、页面复杂度和网络拓扑影…

## 16. 百度离线地图,自己动手改造js文件百度离线地图简单实现, 自己动手改造js文件,本质上就是提前下载离线资源, 对线上请求 - 掘金

- URL: https://juejin.cn/post/7400584032621117440
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-observability`, `cn-mobile-scaling-evolution`, `cn-mobile-error-ux`
- Headings: 首次登录 / 注册免费领取; 百度离线地图,自己动手改造js文件; 百度离线地图简单实现; 1.0前言; 1.0 介绍下load.js文件; 1.1 找到在线请求文件; 1.2 修改请求js文件; 尾言
- Excerpt: 百度离线地图,自己动手改造js文件 配弦的小风 2024-08-08 1,931 阅读5分钟 专栏： JavaScript 关注 百度离线地图简单实现 1.0前言 由于第一次接触百度离线地图,踩了很多坑才了解到原来是这么一回事, 现在简单记录下原理, 方便大家自己修改使用! 本质上就是提前下载离线资源, 对线上请求的js文件内容进行处理, 线上请求修改成本地目录路径! 1. iamges - 存放离线地图访问的一些图片, 例如定位, marker会与一些小图标 2. js/modules - 文件夹存放多个离线模块js内容, 例如marker, infoWindow信息窗口这种, 记住因为随机种子的原因会导致各种请求变量参数改变, 所以都是和min.js的离线请求版本一一对应, (有些百度地图离线设计是就单一个getmodule.js文件, 然后把所有模块写在一起,例如在线百度地图实现就单单一个请求了一个js文件) 3. js/bm_offline_v2_load.js - index.html只需要引入该load.js文件, 可配置自定义路径, 自动启动min.js文件 4. js/…

## 17. 为什么腾讯用 iOS 程序员开发 Android 应用，并且面试官也是 iOS 背景？ - 知乎

- URL: https://www.zhihu.com/question/21140265/answer/3421295422
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-client-state`, `cn-mobile-design`
- Headings: 为什么腾讯用 iOS 程序员开发 Android 应用，并且面试官也是 iOS 背景？; 为什么腾讯用 iOS 程序员开发 Android 应用，并且面试官也是 iOS 背景？; 1/ 关注点分离原则（SoC）的全面解读; 2/ 设计应用架构; 3/ 架构设计实战; 总结; 参考：
- Excerpt: ​直答82消息99+私信创作中心为什么腾讯用 iOS 程序员开发 Android 应用，并且面试官也是 iOS 背景？关注问题​写回答腾讯面试Android 开发Android为什么腾讯用 iOS 程序员开发 Android 应用，并且面试官也是 iOS 背景？我之前去腾讯微信和邮箱面试过android，特别是邮箱。笔试题是6题算法题(考数据结构和算法)，面试官问了几个问题都和android没有一点关系，都是…显示全部 ​关注者293被浏览90,000关注问题​写回答​邀请回答​好问题​4 条评论​分享​查看全部 23 个回答吾Loi​信息技术行业 CEO​ 关注2 人赞同了该回答原文： iOS「Swift|框架|模式|应用」 - 深入探讨应用架构先进社区：「AI PM 人工智能产品管理」主理：Loi无论是iOS 或者 Android 平台下的应用应用开发和架构设计，本质上的方法是相通的。当面试官问到应用架构时，很多求职者往往会说：“当然是MVVM！” 但其实，MVVM是一种设计模式，但它并不是一个架构。我们需要清楚这两者的区别。设计模式是为了解决常见问题而提供的一种可重用的解决方案…

## 18. Android 基础架构组面试题 | 面试 - 知乎

- URL: https://zhuanlan.zhihu.com/p/454514133
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-observability`
- Headings: Android 基础架构组面试题 | 面试; SDK相关; 编译相关; 其他部分; 组件化相关; 路由跳转; 服务发现; 依赖注入
- Excerpt: ​直答82消息99+私信创作中心Android 基础架构组面试题 | 面试首发于程序员百晓生Android 基础架构组面试题 | 面试OpenHarmony小瓜​关注收录于 · 程序员百晓生5 人赞同了该文章作者：究极逮虾户SDK相关面试的时候我觉得哦，这些sdk有任意其实你研究的比较深入就行了，应该能在面试中表现的很好了。还有就是个人建议最好还是在单一方向研究的更深入一点，别的只要大概知道干什么的就行了。配置中心以及灰度测试app必备工具之一，配置中心主要负责的就是动态化的配置，比如文本展示类似这些的。sdk提供方需要负责的是提供动态更新能力，这里有个差异化更新，只更新dif部分，还有就是流量优化等等需要开发同学考虑的。然后可以考虑下存储性能方面的提升等。而abtest也是app必备工具之一了，动态的下发实验策略，之后开发同学可以切换实验的页面。另外主要需要考虑灰度结果计算，分桶以及版本过滤白名单等等。这里只是一个简单的介绍不展开，因为我只是一个使用方。调试组件个人还是更推荐滴滴的Dokit，功能点比较多而且接入相对来说比较简单。而且提供了很多给开发同学定制的能力，可以在debug情…

## 19. Android 面试之20个常见 APP 架构常见面试题~ - 知乎

- URL: https://zhuanlan.zhihu.com/p/529131600
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-scaling-evolution`
- Headings: Android 面试之20个常见 APP 架构常见面试题~; LiveData 是否已经被弃用?; 什么是业务逻辑？为什么将业务逻辑移动到 Data Layer ？; 如何在 ViewModel 中获取系统资源（字符串、颜色等）？; 如何让 Service 与 Compose/ViewModel 进行交互？; 未来平稳过度到 KMM/KMP 的最佳实践有哪些？; ViewModel 被建议当做 State Holders 之后，其在 MVVM 中的职责？; 架构指南中的层级对模块化开发有什么建议么？
- Excerpt: ​直答82消息99+私信创作中心Android 面试之20个常见 APP 架构常见面试题~首发于程序员百晓生Android 面试之20个常见 APP 架构常见面试题~OpenHarmony小瓜​关注收录于 · 程序员百晓生作者：madroid转载地址：https://juejin.cn/post/7106518672981622797LiveData 是否已经被弃用?没有被弃用。在可以预见的未来也没有废弃的计划。LiveData 可以使用简单的方式获取一个易于观察、状态安全的对象。虽然其缺少一些丰富的操作符，但是对于一些简单的 UI 业务场景已经足够。Flow 有 LiveData 相同的功能，其包含大量丰富的操作符，可以简单的完成复杂的业务逻辑处理。相应的会增加一定的使用门槛，如果不需要 Flow 的 全部功能，继续使用 LiveData 即可。更多内容：Migrating from LiveData to Kotlin’s Flow什么是业务逻辑？为什么将业务逻辑移动到 Data Layer ？业务逻辑是给 App 带来价值的东西，是一系列决定 App 如何运行的规则集。比如，如果…

## 20. iOS 架构设计面试 - 思路 任务 架构设计实战 - 知乎

- URL: https://zhuanlan.zhihu.com/p/685625307
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-client-state`, `cn-mobile-error-ux`, `cn-mobile-design`
- Headings: iOS 架构设计面试 - 思路 任务 架构设计实战; 模拟「架构设计面试」; 第一步 深入思路; 关键点是什么？; 面试问题举例：“请设计iOS系统自带的消息应用。”; 第二步 应对任务; 1）理解问题和范围; 2）获取产品需求
- Excerpt: ​直答82消息99+私信创作中心iOS 架构设计面试 - 思路 任务 架构设计实战首发于工程师的应用架构iOS 架构设计面试 - 思路 任务 架构设计实战吾Loi​信息技术行业 CEO​关注收录于 · 工程师的应用架构2 人赞同了该文章​目录收起模拟「架构设计面试」第一步 深入思路关键点是什么？面试问题举例：“请设计iOS系统自带的消息应用。”第二步 应对任务1）理解问题和范围2）获取产品需求第三步 开始设计1）在白板上绘制线框图（wireframes）2）添加实体与后端服务3）添加网络调用4）与面试官的有效沟通总结参考：原文： iOS「Swift|框架|模式|应用」 - 深入探讨应用架构先进社区：「AI PM 人工智能产品管理」主理：Loi 架构设计是一个灵活的过程。刚开始的时候，不必着急有个最终答案，我们要有思想准备，无论是日常推进工作，还是面试中，都可能会根据新发现和结论调整内容。思考的越清晰详细，交流就越顺畅，我们的想法也能更准确地传达出来。架构设计作为应用工程落地的前置环节，是极为关键的一步，需要我们具备更多软技能和以沟通为导向的能力。与把握编程语言和技巧（如Swift）和…

## 21. 2023最新Android Framework面试题合集为什么 Android 要采用 Binder 作为 IPC 机制 - 掘金

- URL: https://juejin.cn/post/7281459744602505270
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-security`, `cn-mobile-scaling-evolution`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; 2023最新Android Framework面试题合集; 为什么 Android 要采用 Binder 作为 IPC 机制？; 这道题想考察什么？; 考生应该如何回答; 往期回顾
- Excerpt: 2023最新Android Framework面试题合集 前小小 2023-09-22 1,804 阅读4分钟 关注 为什么 Android 要采用 Binder 作为 IPC 机制？ 这道题想考察什么？ Binder作为IPC机制的优势。 考生应该如何回答 简单来说，Binder 是android系统工程师为android 定制的一个跨进程通信方法，当然它也不是android 系统原创的，是参考了OpenBinder的实现而引进到Google的。Binder是综合了android系统的特点，从性能，设计架构，安全性等几个方面的综合平衡而设计的，具体的关于Binder的实现细节，朋友们可以参考下面的题目 《描述下Binder机制原理》进行系统学习。 应该从几个方面与传统IPC机制做对比。 性能方面 拷贝数据需要花时间,Binder只需拷贝一次，共享内存无需拷贝，其他的需要拷贝两次。 从速度上来说，Binder仅次于共享内存，优于Socket，消息队列，管道，信号，信号量等。 特点方面 Binder：基于C/S 架构，易用性高。 共享内存： 多个进程共享同一块内存区域，必然需要某种同步机…

## 22. 对标 Notion + Obsidian ，可离线且开源免费的知识管理工具你在用什么工具做笔记和进行知识管理，我想大家会 - 掘金

- URL: https://juejin.cn/post/7343548913033756691
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-security`, `cn-mobile-scaling-evolution`
- Headings: 首次登录 / 注册免费领取; 对标 Notion + Obsidian ，可离线且开源免费的知识管理工具; Anytype 是什么; 安装 Anytype; 使用 Anytype; 对象; Type; Library
- Excerpt: 对标 Notion + Obsidian ，可离线且开源免费的知识管理工具 IT咖啡馆 2024-03-08 5,917 阅读5分钟 专栏： 开源项目推荐 关注 你在用什么工具做笔记和进行知识管理，我想大家会给出各种五花八门的答案。 今天我们介绍一个对标Notion + Obsidian，功能全面、开源免费、本地优先的知识管理工具：Anytype。 Anytype 是什么 Anytype 是一个个人知识库，一个数字大脑，可让您快速捕获、描述和连接信息。您可以使用 Anytype 创建书籍、任务、笔记、想法、文档、工具，并以您想要的任何方式组织它们。 anytype并不是笔记工具大军中的新人，其实它已经出现了有一段时间，经过一段时间的沉淀，现在anytype也逐渐兑现了当初的很多承诺，正一步步的向着他们自己anytype的目标前进。 其实我并不是觉得Notion不好，由 Notion兴起的「模块化」笔记成为了一种事实标准，并被广泛使用。Anytype实际上也在很多方面比照这Notion，但是因为Notion是全SaaS化的，如果你对不能离线这点感到不爽，那可以接着来看看Anytype合不…

## 23. 高频面试题：ReactNative前端面试频率较高的面试题和答案（十六）React Native 是一个由 Facebo - 掘金

- URL: https://juejin.cn/post/7368753329667833919
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`
- Headings: 首次登录 / 注册免费领取; 高频面试题：ReactNative前端面试频率较高的面试题和答案（十六）
- Excerpt: 高频面试题：ReactNative前端面试频率较高的面试题和答案（十六） 夲奋亻Jay 2024-05-15 2,290 阅读4分钟 关注 React Native 是一个由 Facebook 开发的框架，它允许使用 React 来开发原生移动应用。以下是一些在前端面试中可能会问到的关于 React Native 的高频面试题及答案： React Native 是什么？ 答案：React Native 是一个基于 React 构建的框架，允许使用 JavaScript 和 React 的编程方式来开发原生移动应用。 React Native 与 React 有什么不同？ 答案：React Native 允许开发者使用 React 的编程方式来开发原生应用，而不是 Web 应用。它使用原生组件而不是 Web 组件，并且可以访问设备的原生功能。 React Native 的主要优势是什么？ 答案：React Native 的主要优势包括能够使用一套代码库开发跨平台（iOS 和 Android）的应用、拥有接近原生应用的性能、热重载功能以及可以利用现有的 React 生态系统。 在 Reac…

## 24. 免费且离线的同声翻译利器「GitHub 热点速览」开源的翻译软件众多，但大多数依赖于翻译 API 服务，因此就需要联网、 - 掘金

- URL: https://juejin.cn/post/7383971780947099685
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-observability`, `cn-mobile-ux-budget`
- Headings: 首次登录 / 注册免费领取; 免费且离线的同声翻译利器「GitHub 热点速览」; 1. 开源热搜项目; 1.1 离线的 Android 实时翻译软件：RTranslator; 1.2 开箱即用的爬虫工具和框架：katana; 1.3 零代码的游戏开发平台：GDevelop; 1.4 端到端的 WebRTC 技术栈：LiveKit; 1.5 高颜值的 ChatGPT/LLM 聊天应用：lobe-chat
- Excerpt: 免费且离线的同声翻译利器「GitHub 热点速览」 HelloGitHub 2024-06-25 4,043 阅读4分钟 专栏： GitHub 热点速递 关注 开源的翻译软件众多，但大多数依赖于翻译 API 服务，因此就需要联网、有次数限制、并非完全免费。然后，本周上榜的是一款可以离线使用的 Android 翻译软件：RTranslator，它创建于 4 年前，最初也是基于谷歌翻译 API 开发，但在上周发布的 2.0 版本中，采用了全新的 NLLB+Whisper 模型，实现了可离线使用的同声翻译功能，这一改动 Star 数直接一飞冲天！ 接下来上榜的开源项目，包括可当成命令行工具使用的爬虫框架 katana，轻松查看带宽使用情况的命令行工具 bandwhich，零代码开发游戏的 GDevelop，以及端到端的 WebRTC 技术栈 LiveKit，它能简化 Web 实时通信应用的开发。 最后，高颜值的 LLM 聊天应用 lobe-chat，搭配上简化大模型 API 服务的工具 LiteLLM，帮助你轻松打造属于自己的免费 ChatGPT 应用。 本文目录 1. 开源热搜项目 1.1…

## 25. Android 离线优先实战：用 Room + WorkManager 实现弱网下的数据同步Android 离线优先实战 - 掘金

- URL: https://juejin.cn/post/7714503123012403254
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-error-ux`
- Headings: 首次登录 / 注册免费领取; Android 离线优先实战：用 Room + WorkManager 实现弱网下的数据同步; Android 离线优先实战：用 Room + WorkManager 解决弱网下的列表加载问题; 一、什么是离线优先？; 二、明确功能边界; 三、使用 Room 保存列表数据; 四、建立网络接口和 Repository; 五、使用 WorkManager 执行同步
- Excerpt: Android 离线优先实战：用 Room + WorkManager 实现弱网下的数据同步 半片正在掘金 2026-12-02 17 阅读9分钟 关注 Android 离线优先实战：用 Room + WorkManager 解决弱网下的列表加载问题 你是否遇到过这样的场景： 用户打开一个列表页面，接口一直转圈；切到地铁里，页面直接显示“网络错误”；明明刚才看过的数据，重新进入后却什么都没有。 这类问题的根源通常不是页面写得不够好，而是应用把网络接口当成了唯一的数据来源。 这篇文章将以一个文章列表为例，介绍如何使用 Room + Flow + WorkManager 构建一个简单的离线优先方案： 页面优先展示本地数据。 有网络时在后台拉取最新数据。 同步成功后更新数据库，页面自动刷新。 网络暂时不可用时，由 WorkManager 在满足条件后重试。 本文的代码展示核心实现思路，省略了具体依赖版本、网络客户端初始化和完整 UI。实际接入时，需要结合项目已有的 Retrofit、依赖注入和数据库配置进行调整。 一、什么是离线优先？ 传统列表页面通常是这样的： 代码解读复制代码页面打开 ↓…

## 26. 移动端Android开发面试需要怎么面试？ - 知乎

- URL: https://www.zhihu.com/question/265363537/answer/3357110566
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`
- Headings: 移动端Android开发面试需要怎么面试？; 移动端Android开发面试需要怎么面试？; 面试战况（时间排序）; 非技术准备方面; 面试题分享; Java; Android; 网络
- Excerpt: ​直答82消息99+私信创作中心移动端Android开发面试需要怎么面试？关注问题​写回答Android 开发Android移动端Android开发面试需要怎么面试？我是外行，不懂具体的Android开发技术，怎么去面试，找到自己的团队？关注者29被浏览8,538关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 18 个回答sci顶刊 花海一起来学Android​ 关注1 人赞同了该回答在面试的初期，我曾遭遇过一连串的挫折，几乎每参加一次面试都会被拒绝。那时，我心中充满了自我怀疑，开始怀疑自己是否真的能力不足，无法找到工作。然而，我深知工作本身就是一种双向的选择，一家不行，就换另一家。在这个过程中，我逐渐明白，自信是关键。不要因为别人的一句话就全盘否定自己，要坚信自己的实力和能力。面试战况（时间排序）最右二面挂猿辅导一面挂伴鱼offer（两轮技术+一轮HR）顺丰二面挂百度二面挂微博一面挂（一面就问意向薪资，面的还行，要多了没有后续了）老虎证券offer（两轮技术+一轮HR）滴滴一面挂快手简历挂字节offer（三轮技术+一轮HR）美团HR面（三轮技术）腾讯HR面（三轮技术）非…

## 27. 移动端Android开发面试需要怎么面试？ - 知乎

- URL: https://www.zhihu.com/question/265363537/answer/3565223455
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`
- Headings: 移动端Android开发面试需要怎么面试？; 移动端Android开发面试需要怎么面试？; 百度网盘Android一二面凉经(2024); 技术一面; 面试问题(40min); 代码考核(20min); 面试反问(15min); 招聘岗位候选人的技能图谱, 需要有哪些专精？
- Excerpt: ​直答82消息99+私信创作中心移动端Android开发面试需要怎么面试？关注问题​写回答Android 开发Android移动端Android开发面试需要怎么面试？我是外行，不懂具体的Android开发技术，怎么去面试，找到自己的团队？关注者29被浏览8,538关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 18 个回答李景三人不能一直倒霉吧​ 关注10 人赞同了该回答百度网盘Android一二面凉经(2024)笔者作为一名双非二本毕业7年老Android, 最近面试了不少公司, 目前已告一段落, 整理一下各家的面试问题, 打算陆续发布出来, 供有缘人参考。今天给大家带来的是《百度网盘Android一二面凉经(2024)》。 面试职位: 网盘主端研发组_Android高级研发工程师1h = 非算法题(41min)+算法题(11min)+反问(15min)技术一面面试时长: 65min(提问40min + 代码10min + 反问15min)代码考核: 三线程交替无限循环打印"a"、"b"、"c"面试问题(40min)自我介绍颜色拾取器HSV面板是怎么绘制的?HSV和RG…

## 28. iOS开发面试，被问到采用什么架构时，该如何回答比较好？ - 知乎

- URL: https://www.zhihu.com/question/32259690/answer/2352119074
- Skill hints: `cn-mobile-client-state`, `cn-mobile-design`
- Headings: iOS开发面试，被问到采用什么架构时，该如何回答比较好？; iOS开发面试，被问到采用什么架构时，该如何回答比较好？; 关于面试你是否出现过这种问题; 从面试题看核心逻辑
- Excerpt: ​直答82消息99+私信创作中心iOS开发面试，被问到采用什么架构时，该如何回答比较好？关注问题​写回答iOS 开发iOS开发面试，被问到采用什么架构时，该如何回答比较好？这类问题在去大公司面试时应该很容易遇到吧，如某度。 没有架构师经验，就我的理解，一般的APP开发，用系统的tabbarcontroller/navig…显示全部 ​关注者149被浏览29,089关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 7 个回答iOSer搬砖猿iOS技术行业圈：1001906160​ 关注1 人赞同了该回答关于面试你是否出现过这种问题 iOS开发4年，卡在初级和高级中间不上不下，想去冲击一下BATJ等大厂，面试之前背了很多的面试题，结果被一道鹅厂的iOS的原理面试题打击到了......现在的移动开发人才市场上，初中级开发者几乎都是人满为患，互联网公司对移动开发人员的招聘要求也越来越高，尤其是那些大厂，非常看重开发者对底层的掌握。 从面试题看核心逻辑 回到一开始的鹅厂面试题，那么这个题到底考察的是什么？第一点，Timer造成的循环引用与解决方式第二点，如何从结构设计上避免这种循环引…

## 29. iOS开发面试，被问到采用什么架构时，该如何回答比较好？ - 知乎

- URL: https://www.zhihu.com/question/32259690/answer/3421265863
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-a11y`, `cn-mobile-error-ux`
- Headings: iOS开发面试，被问到采用什么架构时，该如何回答比较好？; iOS开发面试，被问到采用什么架构时，该如何回答比较好？; 1/ 区分「设计模式」与「架构」; 2/ 将「架构」分解为「应用层」; 3/ 了解「数据流向」; 4/ 设计一个「离线优先的系统架构」; 总结; 参考：
- Excerpt: ​直答82消息99+私信创作中心iOS开发面试，被问到采用什么架构时，该如何回答比较好？关注问题​写回答iOS 开发iOS开发面试，被问到采用什么架构时，该如何回答比较好？这类问题在去大公司面试时应该很容易遇到吧，如某度。 没有架构师经验，就我的理解，一般的APP开发，用系统的tabbarcontroller/navig…显示全部 ​关注者149被浏览29,089关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 7 个回答吾Loi​信息技术行业 CEO​ 关注7 人赞同了该回答原文： iOS「Swift|框架|模式|应用」 - 深入探讨应用架构先进社区：「AI PM 人工智能产品管理」主理：Loi 作为iOS开发者，我们首先学习了Swift语言，并利用设计模式对其进行进一步构建。现在，我们已经来到了最高层——应用架构。在面试中，应用架构占据了至关重要的地位。它不仅体现在架构设计的面试中。实际上，架构的讨论可能会出现在面试的早期阶段，甚至可能会在第一轮面试中就会涉及。例如，面试官可能会询问我们过去所参与的项目以及我们是如何构建它们的。因此，掌握基本术语并在面试中熟练运用它们…

## 30. iOS开发面试，被问到采用什么架构时，该如何回答比较好？ - 知乎

- URL: https://www.zhihu.com/question/32259690/answer/97068785
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-design`
- Headings: iOS开发面试，被问到采用什么架构时，该如何回答比较好？; iOS开发面试，被问到采用什么架构时，该如何回答比较好？
- Excerpt: ​直答82消息99+私信创作中心iOS开发面试，被问到采用什么架构时，该如何回答比较好？关注问题​写回答iOS 开发iOS开发面试，被问到采用什么架构时，该如何回答比较好？这类问题在去大公司面试时应该很容易遇到吧，如某度。 没有架构师经验，就我的理解，一般的APP开发，用系统的tabbarcontroller/navig…显示全部 ​关注者149被浏览29,089关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 7 个回答春哥大魔王春哥叨叨 公号作者，聊技术、聊架构、聊生活​ 关注纯客户端架构也就只有MVC，MVVM，MOVE，R等，其实核心都差不多，大不了可以把服务端的搭架子方式挪过来说；往大了说可以介绍一下怎么处理缓存的，处理异步的，管理生命周期等，拆分DataSource等；再之后可以聊一聊服务端架构；我感觉这个可以作为一个比较全面的面试题，不同视野，不同水平，不同背景经历的同学会回答出不同的答案，比如我们公司最经典的一道面试题是：“当用户在地址栏里写入http://www.baidu.com并点击回车的时候后端服务是怎么处理的”，其实这道题很全面。发布于2016-0…

## 31. 5年后 Flutter 有机会取代 Android 和 iOS 的原生开发吗? - 知乎

- URL: https://www.zhihu.com/question/437121837/answer/1979597402852835484
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-ux-budget`
- Headings: 5年后 Flutter 有机会取代 Android 和 iOS 的原生开发吗?; 5年后 Flutter 有机会取代 Android 和 iOS 的原生开发吗?; “哥，现在转 Flutter 还有机会吗？还能进大厂吗？还能接单赚钱吗？”; 2025 年的互联网从来没有这么冷过。; 一、别被吓到了：Flutter 不是没机会，而是进入了“优胜劣汰期”; ① 宏观经济在“降本增效”; ② Flutter 足够成熟，不再需要一堆初级搬砖工; 二、2025 年最赚钱的不是纯 Flutter，而是“原生 + Flutter”混合开发
- Excerpt: ​直答82消息99+私信创作中心5年后 Flutter 有机会取代 Android 和 iOS 的原生开发吗?关注问题​写回答iOS前端开发Android 开发AndroidFlutter5年后 Flutter 有机会取代 Android 和 iOS 的原生开发吗?Flutter 是 Google 的'亲儿子',背后有 Google 支撑,现在 Flutter 还有很多不完善的地方,比如申请权限还得使用插件,如果…显示全部 ​关注者153被浏览242,017关注问题​写回答​邀请回答​好问题 6​3 条评论​分享​查看全部 60 个回答道长来吃糖很老实很老实的老实人​ 关注11 人赞同了该回答这两年，我收到最多的私信就是一句话：“哥，现在转 Flutter 还有机会吗？还能进大厂吗？还能接单赚钱吗？”坦白讲，看到这句话，我从来不觉得傻，也不觉得多。因为——2025 年的互联网从来没有这么冷过。裁员、降薪、外包化、项目砍掉、年龄焦虑……做开发的，每个人都感觉自己像被卡在冰箱里。但我想把一个我观察了三年的结论，放在文章最前面：Flutter 没凉，凉的是初级 Flutter。能混合开发、能…

## 32. 字节跳动面试锦集(一)：Android Framework高频面试题总结 - 知乎

- URL: https://zhuanlan.zhihu.com/p/142184204
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`
- Headings: 字节跳动面试锦集(一)：Android Framework高频面试题总结; 推荐阅读; 字节跳动Android三面面经+HR面+总结，已拿Offer; 字节跳动后端开发实习生面试准备+面经; Android应届生被为难，字节面试5轮，最后把面试官收拾了; 字节后端开发面试总结（一面二面）
- Excerpt: ​直答82消息99+私信创作中心字节跳动面试锦集(一)：Android Framework高频面试题总结字节跳动面试锦集(一)：Android Framework高频面试题总结十点数据公众号 ：十点数据 博客：www.blog2019.net 服务于一家大数据公司，专注于Java和Python开发，目前主要从事数据采集分析相关工作​关注他2 人赞同了该文章相关阅读： 字节跳动面试锦集(二)：项目HR高频面试总结 1.AMS 、PMS 1.AMS概述 AMS是系统的引导服务，应用进程的启动、切换和调度、四大组件的启动和管理都需要AMS的支持。从这里可以看出AMS的功能会十分的繁多，当然它并不是一个类承担这个重责，它有一些关联类，这在文章后面会讲到。AMS的涉及的知识点非常多，这篇文章主要会讲解AMS的以下几个知识点： AMS的启动流程。 AMS与进程启动。 AMS家族。 2.AMS的启动流程 AMS的启动是在SyetemServer进程中启动的，在Android系统启动流程（三）解析SyetemServer进程启动过程这篇文章中提及过，这里从SyetemServer的main方法开…

## 33. 我肝了3个月终于整理出了这份超全面的《Android面试题及解析》，面试不再怕的了！ - 知乎

- URL: https://zhuanlan.zhihu.com/p/144255243
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-observability`, `cn-mobile-design`
- Headings: 我肝了3个月终于整理出了这份超全面的《Android面试题及解析》，面试不再怕的了！; Android 基础; Android 高级; 开源框架实战; JAVA 面试题; Flutter 相关面试题全解析; Android 高频面试题集锦; 推荐阅读
- Excerpt: ​直答82消息99+私信创作中心我肝了3个月终于整理出了这份超全面的《Android面试题及解析》，面试不再怕的了！我肝了3个月终于整理出了这份超全面的《Android面试题及解析》，面试不再怕的了！Zz潇晓脱发程序猿：主攻Android架构，熟悉性能优化小程序等​关注48 人赞同了该文章欢迎关注专栏：里面定期分享Android架构技术知识点及解析，还会不断更新的BATJ面试专题，以及安卓相关资料免费分享，欢迎大家关注，如有好的文章也欢迎投稿。不知道有多少人和我一样是年前辞职，结果赶上了疫情，在家里一呆就是几个月！但塞翁失马，焉知非福！我本来就打算年后找工作，正好趁着这段时间，历时3个月，整理了这份可能是市面上最全面的安卓面试题解析大全！从基础到架构进阶，包含了腾讯、百度、小米、阿里、乐视、美团、58、猎豹、360、新浪、搜狐等一线互联网公司面试被问到的题目，涵盖了初中高级安卓技术点。文章中所列主要为大纲部分，详细内容可以在文末自行获取哈！如果你熟练掌握本文中列出的知识点，相信将会大大增加你通过前两轮技术面试的几率！这些内容都供大家参考，互相学习。Android 基础1.Activit…

## 34. 阿里工作十年的Android架构师，总结出2025最新阿里、腾讯、字节、京东等一线大厂高频面试真题合集 - 知乎

- URL: https://zhuanlan.zhihu.com/p/1917023812375023873
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-remote-state`
- Headings: 阿里工作十年的Android架构师，总结出2025最新阿里、腾讯、字节、京东等一线大厂高频面试真题合集; 推荐阅读; Android 开发面试 “108” 问; 互联网大型公司（阿里腾讯百度等）android面试题目(有答案); 还原一场 35K—55K 的腾讯 Android 高工面试; 付费专栏：《Android 面试指南》来自腾讯、阿里巴巴、欢聚时代、美团、聚美优品、悦跑圈等大佬分享的面经
- Excerpt: ​直答82消息99+私信创作中心阿里工作十年的Android架构师，总结出2025最新阿里、腾讯、字节、京东等一线大厂高频面试真题合集阿里工作十年的Android架构师，总结出2025最新阿里、腾讯、字节、京东等一线大厂高频面试真题合集程序员每日分享公众号：编程进阶路 程序员​关注他前言：本文资料是由阿里工作十年架构师提供，属于纯干货篇，总结了最新2020整理收集的一些面试题（都整理成文档,附答案），涵盖了阿里巴巴、腾讯、字节跳动、京东、华为等大厂的Android面试真题，和资深架构师学习路线以及Android架构文档。不管你是要面试大厂还是普通的互联网公司，这些面试题对你肯定是有帮助的，毕竟大厂一定是行业的发展方向标杆，很多公司的面试官同样会研究大厂的面试题。也会对你的架构师之路带来帮助，文中更是有详细的学习规划图，给你带来不一样的阅读感。干货献上：================================================================第一部分：（Android中高级篇）=====================================…

## 35. Flutter 离线优先架构方案：从设计到落地 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2045444696202376790
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-error-ux`
- Headings: Flutter 离线优先架构方案：从设计到落地; 前言; 一、整体架构：离线优先的三大原则; 1. 本地是真相源; 2. 网络只是加速器; 3. 最终一致性; 二、数据流设计：写一条记录，走完一条链路; 2.1 用户操作 → Repository
- Excerpt: ​直答82消息99+私信创作中心Flutter 离线优先架构方案：从设计到落地Flutter 离线优先架构方案：从设计到落地前端徐徐公众号：前端徐徐​关注他2 人赞同了该文章前言这次我们借助 Flutter + Drift（本地数据库） + 一套统一的同步层，目标是：用户无感离线，数据最终一致。文章会从整体架构、数据流、存储策略、冲突处理、以及 AI 辅助落地几个方面展开，希望能给正在做类似方案的朋友一些参考。一、整体架构：离线优先的三大原则在开始写代码之前，我们先对齐几个原则，这决定了整个方案的方向。1. 本地是真相源用户的所有操作，先写入本地数据库（Drift），然后异步同步到服务端。这样即使网络断开，用户也能正常使用。同步失败的数据会进入 Outbox 重试队列，直到成功或达到最大重试次数。这个原则和 Android 官方推荐的离线优先架构一致。我最早做的时候总想着先请求远端再缓存，结果网络一慢就卡住。后来改为本地优先，体验直接提升一个档次。2. 网络只是加速器有网时，数据从远端拉取并更新本地；无网时，直接读本地。用户不感知网络状态切换。我们通过一个 Repository 层来封…

## 36. 七年iOS架构师教你如何一举拿下35K的Offer,（附面试技巧） - 知乎

- URL: https://zhuanlan.zhihu.com/p/373079896
- Skill hints: `cn-mobile-design`
- Headings: 七年iOS架构师教你如何一举拿下35K的Offer,（附面试技巧）; （一）基本信息; （二）教育背景; （三）技术特点; （四）项目经验; （五）个人特点; （六）注意事项; （七）阅读大量笔试题和面试题
- Excerpt: ​直答82消息99+私信创作中心七年iOS架构师教你如何一举拿下35K的Offer,（附面试技巧）首发于iOS开发专栏七年iOS架构师教你如何一举拿下35K的Offer,（附面试技巧）君一​公众号：iOSer 狗血一般的人生，放弃又如何？​关注他收录于 · iOS开发专栏2 人赞同了该文章前言：现在很多人即将毕业或者换工作面临找工作，为了帮助大家，遂写下这篇文章。如果你想进入BAT，抑或拿到高工资，无论你的基础如何，你至少要花三个月时间来准备简历、笔试题、面试题。对于没有项目经验，没有计算机专业背景，甚至没有学历背景的朋友，更需要花时间来准备了，建议半年以上。脱颖而出的简历，一份优秀的简历一定要有以下描述：（一）基本信息1、姓名、手机、邮件这三个信息是必备的，邮件一定不要使用 QQ 邮箱，会显得你很 LOW，建议用 Gmail 邮箱，尤其是 Android 开发者。2、如果你有个人技术博客，一定要放上去，是加分项。如果你没有个人技术博客，我个人建议你可以试着写写文章，将自己的技术点或者项目以技术文章的方式表达出来，放在下面的交流学习群里：834688868，对于放在咱们群里的链接文章的…

## 37. 面试iOS架构师，我们应该做哪些准备？ - 知乎

- URL: https://zhuanlan.zhihu.com/p/433511360
- Skill hints: `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-design`
- Headings: 面试iOS架构师，我们应该做哪些准备？; 前言; 当前技术领域的技术细节类问题; 算法和数据结构类问题; 方案设计思路类问题; 总结; 推荐阅读; 为什么很多程序员没有升级到架构师？
- Excerpt: ​直答82消息99+私信创作中心面试iOS架构师，我们应该做哪些准备？面试iOS架构师，我们应该做哪些准备？ios南方710 558 675 iOS技术交流请加入上方技术交流群​关注前言学如逆水行舟，不进则退。共勉！今天想跟大家分享一下当我们去面试一个架构师。会遇到什么问题？team leader会更看重架构师的那些特点。仅供参考学习，可互相讨论。毕竟不同的人有不同的想法。大致会有的几种类型问题：当前技术领域中的一些技术细节算法和数据结构方案设计思路我也会从以上几个问题来分享自己的一些经验。当前技术领域的技术细节类问题针对第一类问题，我认为是很有必要问的，架构师对技术细节的理解，是很能够影响他做架构时的设计思路的。毕竟每一个领域都有不同，了解不同领域的差异，以及特定领域的技术细节，很影响架构时的设计思路和实现手段。然而，这并不是鼓励大家去挖出各种细节的问题，然后去考察架构师候选人，这里需要有一个度。举个例子：你如何去把一个view的所有subview清空？如果知道NSArray有makeObjectsPerformSelector这个方法的人，他们能够说出直接使用这个方法，然后在sel…

## 38. Android 面试之必问性能优化 - 知乎

- URL: https://zhuanlan.zhihu.com/p/450037669
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-security`
- Headings: Android 面试之必问性能优化; 1，启动优化; 1.1 冷启动、热启动和温启动的优化; 1.1.1 概念; 1.1.2 视觉优化; 1.1.3 启动主题优化; 1.2 代码方面的优化; 1.2.1 冷启动耗时统计
- Excerpt: ​直答82消息99+私信创作中心Android 面试之必问性能优化Android 面试之必问性能优化不上班行不行代码搬运工​关注他2 人赞同了该文章对于Android开发者来说，懂得基本的应用开发技能往往是不够，因为不管是工作还是面试，都需要开发者懂得大量的性能优化，这对提升应用的体验是非常重要的。对于Android开发来说，性能优化主要围绕如下方面展开：启动优化、渲染优化、内存优化、网络优化、卡顿检测与优化、耗电优化、安装包体积优化、安全问题等。1，启动优化一个应用的启动快慢是能够直接影响用户的使用体验的，如果启动较慢可能会导致用户卸载放弃该应用程序。1.1 冷启动、热启动和温启动的优化1.1.1 概念对于Android应用程序来说，根据启动方式可以分为冷启动，热启动和温启动三种。冷启动：系统不存在App进程（如APP首次启动或APP被完全杀死）时启动App称为冷启动。热启动：按了Home键或其它情况app被切换到后台，再次启动App的过程。温启动：温启动包含了冷启动的一些操作，不过App进程依然存在，这代表着它比热启动有更多的开销。可以看到，热启动是启动最快的，温启动则是介于冷启动…

## 39. 面试了10名开发者后，总结了50道iOS面试题 - 知乎

- URL: https://zhuanlan.zhihu.com/p/47747499
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`
- Headings: 面试了10名开发者后，总结了50道iOS面试题; 前言：; 基础：; 底层：; 线程：; http：; app：; 答案：
- Excerpt: ​直答82消息99+私信创作中心面试了10名开发者后，总结了50道iOS面试题首发于Python的那些事儿面试了10名开发者后，总结了50道iOS面试题楚阳​关注他收录于 · Python的那些事儿29 人赞同了该文章前言：金九银十，金九已经过去，到了银十，根据统计，很多人都会选择在三月四月跳槽，原因有很多，企业年后会有大量员工离职，员工觉得老公司待遇不怎么样？薪资不够高，想换个新环境等等原因，所以，十月份就变成了招聘与跳槽的旺季前面一段时间给公司面试了10个iOS开发，自己总结了50道面试题，在此，我分享给大家，希望大家在四月份要找工作的朋友，我的这篇文章能给你有所帮助。基础：1、如何令自己所写的对象具有拷贝功能?2、说说你理解weak属性？3、题目：Swift mutating关键字的使用？4、UIView和CALayer是什么关系?5、下面的代码输出什么？6、@synthesize 和 @dynamic 分别有什么作用？7、动态绑定8、Category（类别）、 Extension（扩展）和继承的区别9、为什么代理要用weak？代理的delegate和dataSource有什么区…

## 40. 面试Android大厂必问的Framework面试题汇总（附答案） - 知乎

- URL: https://zhuanlan.zhihu.com/p/541233539
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-observability`, `cn-mobile-design`
- Headings: 面试Android大厂必问的Framework面试题汇总（附答案）; framework面试问题：; 省略号……（此处省略一个圆周率）; 《Android Framework面试题分类》; 第一章 系统启动流程分析; 第二章 Binder解析; 第三章 Handler解析; 第四章 AMS 解析
- Excerpt: ​直答82消息99+私信创作中心面试Android大厂必问的Framework面试题汇总（附答案）面试Android大厂必问的Framework面试题汇总（附答案）程序猿的码烦​关注3 人赞同了该文章转眼间就又快到金九银十的面试季了，那么我们对于自己Android开发工作应聘，都应准备那些知识点呢？根据近两年，总结网上的以及开发朋友的一些信息。有关framework的面试常常问到的面试题；总结如下：framework面试问题：Android中多进程通信的方式有哪些？进程通信你用过哪些？原理是什么？描述下Binder机制原理？Binder线程池的工作过程是什么样？Handler怎么进行线程通信，原理是什么？Handler如果没有消息处理是阻塞的还是非阻塞的？handler.post(Runnable) runnable是如何执行的？handler的Callback和handlemessage都存在，但callback返回true，handleMessage还会执行么？Handler的sendMessage和postDelay的区别？怎么跨进程传递大图片？各种跨进程传输数据的方式及各自优缺…

## 41. Android 架构面试一般都问些啥？需要怎么去应对？ - 知乎

- URL: https://zhuanlan.zhihu.com/p/578592220
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-scaling-evolution`
- Headings: Android 架构面试一般都问些啥？需要怎么去应对？; 1.啥是组件化？为啥要组件化？; 2如何组件化？; 组件化项目架构图; 3组件间如何进行通信？; 组件化开发要注意的几个点：; Android 架构学习手册; 深入理解Gradle框架
- Excerpt: ​直答82消息99+私信创作中心Android 架构面试一般都问些啥？需要怎么去应对？首发于移动端开发技术探索Android 架构面试一般都问些啥？需要怎么去应对？小帅给大家分享我从业多年的理解和看法，也为大家解答疑惑，带领小白从零基础开始了解并喜欢这个技术行业。​关注收录于 · 移动端开发技术探索“你现在客户端的架构是怎么样的？”这是前几天我在脉脉职言平台看到的一道题面试题。什么是架构？架构可以是实际工程中的代码架构（MVC、MVP、MVVM），是一种软件架构模式，是App实现过程中的一种编码模式或者编码规范。也可以是一种应用分层架构（组件化、容器化、平台化）这次我们先来聊聊“组件化”！先来看看一位童鞋在字节跳动二面遇到的问题：“你认为什么是组件化？你的项目为什么要组件化？”“你认为组件化的优缺点有哪些？”“如何处理组件化后多Application问题？”“组件之间AndroidManifest有哪些合并问题？”“module和app之间的区别是什么？”“组件间如何完成通信？”“你使用ARouter通信，那它的原理你能介绍一下吗？”……带着上述面试中经常被问的问题，我们来走进组件化。…

## 42. 一段凄惨Android 面试经历分享，败在了项目架构原理上…… - 知乎

- URL: https://zhuanlan.zhihu.com/p/625355409
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-observability`, `cn-mobile-scaling-evolution`
- Headings: 一段凄惨Android 面试经历分享，败在了项目架构原理上……; Jetpack 部分：https://qr18.cn/A0gajp; Compose 知识点部分：https://qr18.cn/A0gajp; 推荐阅读; 后端开发面试总结（java）; 三年半 Java 后端鹅厂面试经历; 2025互联网大厂最全 Java 面试八股文题库（持续更新版）; java的面试真的卷到家了
- Excerpt: ​直答82消息99+私信创作中心一段凄惨Android 面试经历分享，败在了项目架构原理上……首发于移动端开发技术探索一段凄惨Android 面试经历分享，败在了项目架构原理上……小帅给大家分享我从业多年的理解和看法，也为大家解答疑惑，带领小白从零基础开始了解并喜欢这个技术行业。​关注收录于 · 移动端开发技术探索1 人赞同了该文章大家应该看过很多分享面试成功的经验，但根据幸存者偏差的理论，也许多看看别人面试失败在哪里，对自己才更有帮助。这是一位网友分享的面试经历，他准备了3个月，刚刚参加完字节跳动的第三面，视频面，嗯，挂了…网友：你好，大佬大佬：你好网友：最近出去面试，很多面试官问了MVVM相关问题大佬：嗯嗯，回答的怎么样？网友：上来DataBinding，ViewModel，LiveData一套给我搞晕了，我估计我要挂了大佬：是的，稍微对MVVM有一点经验的面试官都会请你举例说明，好证明你确实对MVVM有着正确，深入的理解！网友：大佬觉得我应该如何回答好啊？大佬：首先，你要分析你为什么使用MVVM，它相对于其他MVP这类架构师如何解决你的项目问题的，另外，还要回答jetpack使用…

## 43. 面试笔记：Android 架构岗，一次4小时4面的体验 - 知乎

- URL: https://zhuanlan.zhihu.com/p/628692554
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`
- Headings: 面试笔记：Android 架构岗，一次4小时4面的体验; 面试准备，自我模拟提问：（复盘评价：还是不够悲观）; JD; JD拆解; 组件化的经验; APM的经验; 移动DevOps经验; 安卓端性能优化
- Excerpt: ​直答82消息99+私信创作中心面试笔记：Android 架构岗，一次4小时4面的体验首发于程序员百晓生面试笔记：Android 架构岗，一次4小时4面的体验OpenHarmony小瓜​关注收录于 · 程序员百晓生作者：橘子树此次面试一共4面4小时，中间只有几分钟间隔。对持续的面试状态考验还是蛮大的。关于面试的心态，保持悲观的乐观主义心态比较好。面前做面试准备时保持悲观，尽可能的做足准备。面后积极做复盘，乐观的接受最终结果。切忌急于下结论，哪怕面试当场明显感觉好或不好。快思考时我常会放大积极面信息而缩小负面影响，导致做了过于乐观的抉择，回来后或者隔一天以后再思考，这时候可以做到慢思考，通过复盘来下一个更为理智的决断。面试准备，自我模拟提问：（复盘评价：还是不够悲观）JD1.负责App核心架构设计，涉及组件化结构、APM、DevOps、热修复等2.负责App性能优化，设计启动、内存、卡顿 Crash等App性能指标3.理解业务，使用技术来驱动业务架构的升级与迭代 4.负责研发效能体系建设，提升研发流程效率建设5.负责规划Android架构的技术方向以及重难点攻克岗位要求:8年以上Andr…

## 44. 面试笔记：Android 架构岗，一次4小时4面的体验 - 知乎

- URL: https://zhuanlan.zhihu.com/p/649054476
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`
- Headings: 面试笔记：Android 架构岗，一次4小时4面的体验; 面试准备，自我模拟提问：（复盘评价：还是不够悲观）; JD拆解; 组件化的经验; APM的经验; 移动DevOps经验; 安卓端性能优化; 研发流程优化，提升研发效率
- Excerpt: ​直答82消息99+私信创作中心面试笔记：Android 架构岗，一次4小时4面的体验首发于移动端开发技术探索面试笔记：Android 架构岗，一次4小时4面的体验小帅给大家分享我从业多年的理解和看法，也为大家解答疑惑，带领小白从零基础开始了解并喜欢这个技术行业。​关注收录于 · 移动端开发技术探索1 人赞同了该文章作者：橘子树此次面试一共4面4小时，中间只有几分钟间隔。对持续的面试状态考验还是蛮大的。关于面试的心态，保持悲观的乐观主义心态比较好。面前做面试准备时保持悲观，尽可能的做足准备。面后积极做复盘，乐观的接受最终结果。切忌急于下结论，哪怕面试当场明显感觉好或不好。快思考时我常会放大积极面信息而缩小负面影响，导致做了过于乐观的抉择，回来后或者隔一天以后再思考，这时候可以做到慢思考，通过复盘来下一个更为理智的决断。面试准备，自我模拟提问：（复盘评价：还是不够悲观）之前贴出JD描述的行为略欠考虑，已删。虽然多数JD比较通用，不过还是要不贴为好。JD拆解组件化的经验什么是组件化组件化最早在上世纪被提出用于unix系统模块设计，后来广泛应用于前端与后端模块。目前在移动端组件化方案是对模块…

## 45. 2023年最全Android架构师面试的200题解析（Java基础Android四大组件性能优化Framework源码等） - 知乎

- URL: https://zhuanlan.zhihu.com/p/659737553
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-scaling-evolution`
- Headings: 2023年最全Android架构师面试的200题解析（Java基础Android四大组件性能优化Framework源码等）; Android最全架构师题目将包含如下技术范围：; Android最全架构师面试题（后面已整理了参考答案文档）：; 推荐阅读; Android性能优化面试题集锦; Android 面试汇总（二）----MV*架构; 架构工程（Android）; Android初级、中级、高级、资深工程师(架构师、专家)技能图谱
- Excerpt: ​直答82消息99+私信创作中心2023年最全Android架构师面试的200题解析（Java基础Android四大组件性能优化Framework源码等）2023年最全Android架构师面试的200题解析（Java基础Android四大组件性能优化Framework源码等）Android老皮路上的传道士​关注他Android最全架构师题目将包含如下技术范围：Android开发基础：包括Android系统架构、编程语言（Java或Kotlin）、Android应用组件生命周期、Android系统基本机制和技术（如广播、服务、内容提供器、存储机制）等。Android的UI开发：包括设计和实现高质量、可用性和可维护性的应用界面。Android应用的性能优化和调试技术：包括如何利用Android平台工具优化应用的启动时间、帧率、内存使用、电量使用等。Android应用的网络通信：包括使用HTTP协议访问网络数据、使用网络状态监听器处理网络变化等。Android的数据持久化：包括使用SQLite数据库、SharedPreferences、文件存储等方式实现数据持久化。Android的多媒体开发…

## 46. AB实验设计：离线时空分流及其应用货运双边市场AB实验存在诸多挑战：如何缓解组间运力竞争？如何规避用户歧视？如何降低数据 - 掘金

- URL: https://juejin.cn/post/7366972839780204594
- Skill hints: `cn-mobile-offline-sync`
- Headings: 首次登录 / 注册免费领取; AB实验设计：离线时空分流及其应用; 一、背景; 1.1 常规实验的局限性; 1.2 时空分流; 1.2.1 基本概念; 1.2.2 Bias Variance Tradeoff; 1.3 Variance和Bias的度量
- Excerpt: AB实验设计：离线时空分流及其应用 货拉拉技术 2024-05-10 3,919 阅读11分钟 专栏： AB实验 关注 在本系列的第一期文章中，我们介绍了货运双边市场实验设计面临的诸多挑战：货运双边市场因果推断系列（第一期）， 主要表现为常规实验方式（如用户id分流、session_id分流）易出现实验组和对照组相互干扰，导致实验结果有偏，或常规实验方式存在用户歧视问题而无法进行。 对此，需要使用时空分流这样更为复杂的实验形式来减轻或消除上述问题。本文着重介绍离线时空分流的原理和使用步骤。 一、背景 1.1 常规实验的局限性 假设我们在高峰期上线AB实验，实验组策略相比对照组更能吸引司机，则常规实验方式如用户id分流实验会存在以下问题： 1. 运力竞争导致实验收益测算有偏（Bias） ：由于实验组用户和对照组大体处于同一时空，两者共享（或竞争）同一个相对稀缺的运力池，实验组策略更吸引司机，意味着司机更愿意接实验组的单，相当于实验组把对照组的司机给“吸走”了，提高了实验组被接单的概率，降低了对照组被接单的概率。这违背了“实验对象之间互不干扰”的SUTVA假设（实验组的变好部分建立在对照组…

## 47. 离线版问卷-可集成到现有系统某天在【掘金】看到低代码相关文章，结合自己开发过那么多的项目，系统集成 “表单”、“问卷”、 - 掘金

- URL: https://juejin.cn/post/7412850227402686502
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-security`, `cn-mobile-observability`
- Headings: 首次登录 / 注册免费领取; 离线版问卷-可集成到现有系统; 离线版问卷; 💡前言; 🎨 预览; 🌈 技术栈; 📦 仓库; 💻 初始化
- Excerpt: 离线版问卷-可集成到现有系统 胡小五 2024-09-10 1,586 阅读5分钟 关注 @TOC 离线版问卷 💡前言 某天在【掘金】看到低代码相关文章，结合自己开发过那么多的项目，系统集成 “表单”、“问卷”、”考试” 还是挺常见的，查阅了好多开源项目，都是独立的一个系统，很难集成到现有的项目中，于是我在想：为什么不能有一款【离线版问卷】，它提供 ”设计问卷页面“ ，也提供 “渲染问卷页面”，它只关心数据，不关心集成到哪个系统，不关心集成到哪个功能。 亮点 提供 “设计问卷” 页面 提供 “填写问卷” 页面 提供 “只读问卷” 页面 提供 “简洁填写问卷” 页面 提供 “简洁只读问卷” 页面 数据安全，点击【提交】按钮后，提交回调函数由“宿主系统”提供 场景 想开发一款【问卷系统】，不用从0开始去构建：控件模型、事件交互、逻辑解析、问卷渲染，拿来即用。 想开发一款【活动系统】，每个活动需要填写的 “报名信息” 不一样，引入【离线版问卷】，可进行动态配置填写字段。 题外话 项目目前处于小孩子刚出生阶段，会有很多的需要待完善的点，各位大佬有意见和需求和项目不足点欢迎提出来(邮箱：wx.o…

## 48. app启动速度优化，2024Android高级面试题总结，大厂直通车！_面试题启动优化1、设计思想六大原则 2、三大设计 - 掘金

- URL: https://juejin.cn/post/7417841432905629750
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-observability`, `cn-mobile-a11y`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; app启动速度优化，2024Android高级面试题总结，大厂直通车！_面试题启动优化
- Excerpt: app启动速度优化，2024Android高级面试题总结，大厂直通车！_面试题启动优化 机器学习之心AI 2024-09-23 233 阅读4分钟 关注 1、设计思想六大原则 2、三大设计模式 3、数据结构 4、算法 第二章：程序性能优化 1、启动速度和执行效率优化 2、布局检测与优化 3、内存优化 4、耗电优化 5、网络传输与数据存储优化 6、APK大小优化 7、屏幕适配 8、OOM问题原理解析 9、ANR问题解析 10、Crash监控方案 第三章：开发效率优化 1、分布式版本控制系统Git 2、自动化构建系统Gradle 第四章：一线大厂在APP性能优化的实践 1、启动优化 支付宝APP：通过安装包重排布局优化Android端启动性能 抖音BoostMultiDex 优化实践：Android 低版本上APP 首次启动时间减少80% 手机淘宝在APP启动优化的思考和实践 2、流畅度 Android中的卡顿丢帧原因分析 应用宝、讯飞输入法无障碍服务导致的整机卡顿分析 今日头条图文详情页秒开实践 3、APK大小优化 抖音在APK包大小资源优化方面的实践 4、布局优化 优酷APP响应式布局…

## 49. 前端面试高频考点——手写new引言 在JS 中，new操作符是一个非常重要的特性，它允许我们创建对象并调用构造函数来初始 - 掘金

- URL: https://juejin.cn/post/7447859627940397056
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; 前端面试高频考点——手写new; 引言; new操作符的作用; new操作符的工作原理; 手写new; 总结
- Excerpt: 前端面试高频考点——手写new blzlh 2024-12-14 1,549 阅读4分钟 关注 引言 在JS 中，new操作符是一个非常重要的特性，它允许我们创建对象并调用构造函数来初始化这些对象。在面试中，手写new是一个非常常见的考点。本文将深入探讨new操作符的工作原理，并通过手写实现一个类似new操作符功能的函数。 new操作符的作用 在JS中，使用new操作符可以创建一个新的对象，并将这个对象的原型链链接到构造函数的原型对象上。同时，它还会执行构造函数，并将构造函数中的this 绑定到新创建的对象上。这样，我们就可以通过构造函数来初始化新创建的对象的属性和方法。 例如，以下是使用new操作符创建一个Person对象的示例，来帮助我们理解new到底都干了些什么事: javascript 代码解读复制代码function Person(name,age){ this.name = name; this.age = age; } Person.prototype.sayName=function(){ console.log(this.name); } // new 实例化运算符 …

## 50. 彻底讲透医院移动端手持设备PDA离线同步架构：从"记账本"到"分布式共识"，吊打面试官第一层：幼儿园版 —— 为什么要有 - 掘金

- URL: https://juejin.cn/post/7609968652860522522
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`
- Headings: 首次登录 / 注册免费领取; 彻底讲透医院移动端手持设备PDA离线同步架构：从"记账本"到"分布式共识"，吊打面试官; 第一层：幼儿园版 —— 为什么要有这个算法？; 第二层：小学生版 —— 用“草稿本”和“作业本”理解; 第三层：初中生版 —— 数据结构的雏形; 3.1 普通笔记本的局限; 3.2 给数据加“贴纸”; 3.3 增量同步的雏形
- Excerpt: 彻底讲透医院移动端手持设备PDA离线同步架构：从"记账本"到"分布式共识"，吊打面试官 豆苗学前端 2026-02-24 658 阅读18分钟 专栏： 前端面试 关注 一套解决"手术室铅门屏蔽导致WiFi掉线"的工业级方案，如何从生活常识进化成分布式系统理论？ 第一层：幼儿园版 —— 为什么要有这个算法？ 想象一下，你是一个在手术室工作的护士。 场景还原： 你拿着一个PDA（像一个大手机）给病人做登记 手术室的铅门像一个大铁盖子，WiFi信号根本穿不进来 电梯里、地下室、病区走廊，网络时有时无 问题来了： 如果你每次点“保存”都要等网络响应，那在信号差的地方，APP就会一直转圈圈，甚至闪退。病人等着做手术，你却在和机器怄气。 最朴素的想法： 能不能不管有没有网，我先记下来？等有网的时候，手机自己悄悄传上去，别让我操心。 这就是算法的原点：本地优先（Offline-First） ——网络只是用来同步的工具，不是工作的前提。 第二层：小学生版 —— 用“草稿本”和“作业本”理解 我们把整个过程简化成小学生写作业的场景。 传统模式（在线模式） ： 老师（服务器）说：“写作业必须在我眼皮底下写…

## 51. 如何面试 iOS 工程师？ - 知乎

- URL: https://www.zhihu.com/question/19604641/answer/3416434386
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-observability`, `cn-mobile-error-ux`
- Headings: 如何面试 iOS 工程师？; 如何面试 iOS 工程师？; 一/ 规划; 1）“如何为iOS应用的开发过程制定项目时间和计划？”; 2）“你是如何估计一个任务开发时间的？”; 3）“如何为iOS任务创建技术设计文档？”; 二/ 测试; 1）“在iOS开发中，单元测试和集成测试的含义是什么？”
- Excerpt: ​直答82消息99+私信创作中心如何面试 iOS 工程师？关注问题​写回答面试iOS 开发程序员面试iOS 工程师如何面试 iOS 工程师？关注者5,553被浏览922,935关注问题​写回答​邀请回答​好问题 2​7 条评论​分享​查看全部 82 个回答吾Loi​信息技术行业 CEO​ 关注3 人赞同了该回答原文： iOS「Swift|框架|模式|应用」 - 管理代码社区：看答案主理：Loi 在准备iOS面试时，你需重点掌握Swift编程语言、UIKit框架以及编码实践。这些是iOS开发的核心，但要成为一名优秀的iOS开发者，仅有这些知识还不够。真正的专业人士，其代码质量自然不在话下，更重要的是，他们懂得如何规划项目、解决和测试复杂问题，以及撰写文档。这些能力，是区分优秀开发者与资深iOS专业开发者的重要标准。 在一个完整的招聘流程中，这些技能会在管理面试或家庭评估阶段被评估，而在这个过程中，我们始终坚守的核心原则就是“质量优先”。 以下内容围绕四个方面展开，以帮助更好地管理项目：确保具备规划和特性管理项目的能力，并掌握开发技术文档的相关知识。讨论测试，包括单元测试、集成测试和性能…

## 52. 如何面试 iOS 工程师？ - 知乎

- URL: https://www.zhihu.com/question/19604641/answer/56306604
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-security`
- Headings: 如何面试 iOS 工程师？; 如何面试 iOS 工程师？
- Excerpt: ​直答82消息99+私信创作中心如何面试 iOS 工程师？关注问题​写回答面试iOS 开发程序员面试iOS 工程师如何面试 iOS 工程师？关注者5,553被浏览922,935关注问题​写回答​邀请回答​好问题 2​7 条评论​分享​查看全部 82 个回答张之诚​ 关注455 人赞同了该回答这个问题已经有很多优秀的答案了，但最近一周面试了很多iOS开发，也准备了一些题目，忍不住发上来...首先需要声明的是，此次的面试者大多在有1~3年的iOS开发经验，并非需要找一个真正的大牛，所以我准备的题目，自己觉得大多数还是比较基础，比较能够看出这个层次的人的水准的。如果你也是个有3年左右开发经验的从业者，不妨一试。面试开始的时候，我会让面试者选择一个他最熟悉的项目，给我们介绍一下它的技术架构，以及面试者在其中参与的模块和具体工作。因为我本人很讨厌面试上来做自我介绍，所以我一般开门见山，直接开始讲项目了。事实上，很多开发者并不明白我提到的“架构”的具体意思，有些人说了一大堆产品的功能，还有人说的非常笼统（比如，遵循MVC架构之类），一般这种时候我会打断他们，直接让他们给我讲一下这个APP的层次结构…

## 53. Android开发面试，framework方面问题怎么回答？ - 知乎

- URL: https://www.zhihu.com/question/596120597/answer/3130312368
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-security`, `cn-mobile-design`
- Headings: Android开发面试，framework方面问题怎么回答？; Android开发面试，framework方面问题怎么回答？; 前言; Android开发者在Framework上面临的困扰; 第一章 Android系统启动流程; 第二章 跨进程通信IPC; 第三章 Handler源码解析; 第四章 AMS 源码解析
- Excerpt: ​直答82消息99+私信创作中心Android开发面试，framework方面问题怎么回答？关注问题​写回答面试Android 开发Android 开发入门Android开发面试，framework方面问题怎么回答？关注者12被浏览3,476关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 10 个回答胡哥的黑板刷​ 关注5 人赞同了该回答前言在内卷尤为严重的技术领域，面试的难度也是水涨船高、层层加码，对广大候选人的要求愈发严苛：熟悉起底层原理，阅读源码作为过来人，发现很多面试者都在 Android Framework上屡屡碰壁，毕竟它始终穿插在 App 整个研发生命周期中，不管是从 0 到 1 的建立阶段，还是从 1 到 N 打磨阶段，都离不开Framework。所以与它相关的知识都尤为重要，面试官会通过连环炮来试探你相关技能的边际所在。就比如以下的面试题你了解Android系统启动流程吗？Android中多进程通信的方式有哪些？为什么 Android 要采用 Binder 作为 IPC 机制？system_server 为什么要在 Zygote 中启动，而不是由 ini…

## 54. Android开发面试，framework方面问题怎么回答？ - 知乎

- URL: https://www.zhihu.com/question/596120597/answer/3346919185
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-remote-state`, `cn-mobile-security`
- Headings: Android开发面试，framework方面问题怎么回答？; Android开发面试，framework方面问题怎么回答？; 前言; 面试题传送门; 面试题传送门; 一、你了解 Android 系统启动流程吗？; 二、system_server 为什么要在 Zygote 中启动，而不是由 init 直接启动呢？; 三、为什么要专门使用 Zygote 进程去孵化应用进程，而不是让system_server去孵化呢？
- Excerpt: ​直答82消息99+私信创作中心Android开发面试，framework方面问题怎么回答？关注问题​写回答面试Android 开发Android 开发入门Android开发面试，framework方面问题怎么回答？关注者12被浏览3,476关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 10 个回答程序员小赵​ 关注1 人赞同了该回答前言大家都知道现在 Android Framework 成为头部公司必不缺少的技术栈之一，尤其是熟悉 Franmework 源码的 Android 开发者，在面试中往往会占到很大的优势那我今天就带来Android Framework 比较高刷的面试题分享，总共包含以下四大类：系统启动流程面试题解析 Binder 面试题解析 Handler面试题解析 AMS面试题解析话不多说，直接接上面试题！！！！面试题传送门面试题传送门一、你了解 Android 系统启动流程吗？当按电源键触发开机，首先会从ROM中预定义的地方加载引导程序BootLoader 到 RAM中，并执行BootLoader程序启动Linux Kernel，然后启动用户级别的第一个…

## 55. 老许，你要转Flutter不要？只要你开金口，面试题现在就给你送来 - 知乎

- URL: https://zhuanlan.zhihu.com/p/100580620
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-design`
- Headings: 老许，你要转Flutter不要？只要你开金口，面试题现在就给你送来; 概述; Dart; Flutter; 推荐阅读; 16个behavior question 的面试官解析及tips; 16个behavior question 的面试官解析及tips; 面试一个人，你只问他四个问题就够了 ！
- Excerpt: ​直答82消息99+私信创作中心老许，你要转Flutter不要？只要你开金口，面试题现在就给你送来首发于xiangzhihong的专栏老许，你要转Flutter不要？只要你开金口，面试题现在就给你送来小新快跑工程师 csdn博客：https://blog.csdn.net/xiangzhihong8著《React Native移动开发实战》、《Kotlin入门与实战》，《React Native开发进阶》和《Weex跨平台开发实战》与《H5开发实战》《Flutter跨平台应用开发实战》开发交流群：515980159​关注他收录于 · xiangzhihong的专栏8 人赞同了该文章概述Flutter是Google推出的一套开源跨平台UI框架，可以快速地在Android、iOS和Web平台上构建高质量的原生用户界面。在过去的一年里，Flutter的更新频率是相当的快，也有很多的公司开始使用它来进行跨平台应用开发，可以说，将Flutter称为2019年最流行的跨平台技术也不为过。在研究了Hybrid APP、React Native和Weex等技术之后，为在今年的早些时候也入了Flutte…

## 56. Flutter这么火，2020跳槽都要准备哪些面试题？ - 知乎

- URL: https://zhuanlan.zhihu.com/p/102193331
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-design`
- Headings: Flutter这么火，2020跳槽都要准备哪些面试题？; 概述; Dart; Flutter; 推荐阅读; 更新谷歌、微软等大企业AI面经，附开发者面试前的准备工作; FB, Uber, Airbnb等数据岗面试分析集锦; 资深架构师杨波：面试过近千人，我总结出的几个面试技巧
- Excerpt: ​直答82消息99+私信创作中心Flutter这么火，2020跳槽都要准备哪些面试题？首发于Flutter跨平台开发终极之选Flutter这么火，2020跳槽都要准备哪些面试题？FlutterDeveloperB站：Android架构解析；简书：Alvin老师​关注他收录于 · Flutter跨平台开发终极之选76 人赞同了该文章作者：xiangzhihong8原文链接：https://blog.csdn.net/xiangzhihong8/article/details/103788670来源：csdn概述Flutter是Google推出的一套开源跨平台UI框架，可以快速地在Android、iOS和Web平台上构建高质量的原生用户界面。在过去的一年里，Flutter的更新频率是相当的快，也有很多的公司开始使用它来进行跨平台应用开发，可以说，将Flutter称为2019年最流行的跨平台技术也不为过。在研究了Hybrid APP、React Native和Weex等技术之后，为在今年的早些时候也入了Flutter的坑。总的来说，不管是从社群和社区的活跃来看，还是从技术的水准上来看，Flu…

## 57. 2025年Flutter面试常见开发问题 - 知乎

- URL: https://zhuanlan.zhihu.com/p/1919065493203039159
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-client-state`, `cn-mobile-scaling-evolution`, `cn-mobile-design`
- Headings: 2025年Flutter面试常见开发问题; 推荐阅读; 你要知道的21道软件设计 + 面向对象的面试题; 框架系列|Hibernate12道必看面试题; 确定过眼神，这个才是我想要的 Skill ，一句话画高质量的架构图！！！; 程序员System Design面经准备
- Excerpt: ​直答82消息99+私信创作中心2025年Flutter面试常见开发问题2025年Flutter面试常见开发问题程序员每日分享公众号：编程进阶路 程序员​关注他 本文主要介绍Flutter面试常见开发问题Flutter 使用了一种全新的方法，您可以使用 widgets代替 Views 。Android 中的 View 主要是布局的一个元素，但在 Flutter 中，Widget 几乎就是一切。从按钮到布局结构的一切都是小部件。这里的优势在于可定制性。想象一下 Android 中的一个按钮。它具有文本等属性，可让您向按钮添加文本。但是 Flutter 中的按钮不是将标题作为字符串，而是另一个小部件。这意味着**在按钮内你可以有文本、图像、图标和几乎任何你可以想象的东西，**而不会打破布局限制。这也让您可以非常轻松地制作自定义小部件，而在 Android 中制作自定义视图是一件相当困难的事情。拖拽不是比在代码中制作布局更容易吗？在某些方面，确实如此。但是 Flutter 社区中的很多人更喜欢代码方式，但这并不意味着无法实现拖拽。如果你完全喜欢拖拽，那么 Flutter Studio 是我推…

## 58. IOS 终极面试指南（一） - 知乎

- URL: https://zhuanlan.zhihu.com/p/1962526611174847574
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-security`
- Headings: IOS 终极面试指南（一）; IOS 终极面试指南（一）; 前言; 这本书面向的对象; 这本书涵盖的内容; 为了充分利用本书; 使用的约定; 联系我们
- Excerpt: ​直答82消息99+私信创作中心IOS 终极面试指南（一）首发于OpenDocCNIOS 终极面试指南（一）绝不原创的飞龙掠夺·扩张·投机·博弈 ️wizardforcel​关注他收录于 · OpenDocCNIOS 终极面试指南（一） 原文：zh.annas-archive.org/md5/a25530be5b8381f911ebfe974c15e15c 译者：飞龙 协议：CC BY-NC-SA 4.0前言自从苹果公司推出其首个 iPhone 开发 SDK（那时 iOS 就是用这个名字）以来，已经过去了许多年，iOS 生态系统已经成为世界上最具影响力的生态系统之一。为了支持数十亿台设备并使用最新的技术，对 iOS 开发者的需求始终很高。然而，事情已经变得更加复杂。在 2009 年，添加一个简单的表格视图或按钮就足以获得一份工作。然而，如今，这些任务甚至不会在面试中被问到。今天的知识范围如此广泛，以至于面试官关注的不仅仅是基础知识。今天 iOS 开发世界的复杂性，加上激烈的竞争，已经形成了一个多样化的招聘流程，这个流程不仅需要构建一个简单的屏幕。因此，我们迫切需要在专业和广泛的基础上做…

## 59. IOS 终极面试指南（四） - 知乎

- URL: https://zhuanlan.zhihu.com/p/1962527012129333961
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-observability`
- Headings: IOS 终极面试指南（四）; IOS 终极面试指南（四）; 第四部分：设计和架构; 第十一章：解决复杂问题的设计模式; 使用 MVC/MVVM 构建用户界面; 使用 MVC 和 MVVM 解决不同的问题; 学习 MVC; 探索 MVVM
- Excerpt: ​直答82消息99+私信创作中心IOS 终极面试指南（四）首发于OpenDocCNIOS 终极面试指南（四）绝不原创的飞龙掠夺·扩张·投机·博弈 ️wizardforcel​关注他收录于 · OpenDocCNIOS 终极面试指南（四） 原文：zh.annas-archive.org/md5/a25530be5b8381f911ebfe974c15e15c 译者：飞龙 协议：CC BY-NC-SA 4.0第四部分：设计和架构这是本书的最后一部分，在这里我们释放了代码设计和架构的力量。我们将涵盖不同的设计模式，例如 MVVM 和依赖注入，讨论架构，并为编码评估做准备。到这一部分结束时，我们将准备好成功结束面试并收到我们的工作提案。在这一部分，我们有以下章节：第十一章，解决复杂问题的设计模式 第十二章，深入应用架构 第十三章，通过编码评估 第十一章：解决复杂问题的设计模式在前面的章节中，我们讨论了 iOS 开发的不同方面。我们涵盖了 UIKit、Swift、响应式编程、SwiftUI、Core Data 以及更多。这些构建块帮助我们达到下一个层次——设计模式。设计模式就像工具。每一个都解决…

## 60. IOS 终极面试指南（五） - 知乎

- URL: https://zhuanlan.zhihu.com/p/1962527131230790786
- Skill hints: `cn-mobile-error-ux`, `cn-mobile-design`
- Headings: IOS 终极面试指南（五）; IOS 终极面试指南（五）; 第十三章：如何在编码评估中取得优异成绩; 现场编码的成功; 了解不同的现场编码测试; 白板面试; 在线面试; 结合两个世界——面对面编码面试
- Excerpt: ​直答82消息99+私信创作中心IOS 终极面试指南（五）首发于OpenDocCNIOS 终极面试指南（五）绝不原创的飞龙掠夺·扩张·投机·博弈 ️wizardforcel​关注他收录于 · OpenDocCNIOS 终极面试指南（五） 原文：zh.annas-archive.org/md5/a25530be5b8381f911ebfe974c15e15c 译者：飞龙 协议：CC BY-NC-SA 4.0第十三章：如何在编码评估中取得优异成绩在上一章中，我们深入讨论了架构。架构讨论往往非常理论化和方法论；同样可以说，设计模式讨论也是如此。在本章中，我们将深入探讨实质内容——代码、使用 Xcode 以及玩转算法。我们将涵盖与编码面试任务相关的所有内容，例如以下内容： 如何在现场编码面试中取得成功，不同的测试，以及如何像专业人士一样编码 如何通过讨论不同的技能和复习家庭评估示例来在家评估中脱颖而出 如何避免在面试中可能引起红灯的失误 这将是最后一章！你将在本章结束时为你的第一次面试做好充分准备。现在，让我们直接进入现场编码面试的技巧。现场编码的成功现场编码面试可能是整个过程中最令人畏惧的。…

## 61. Flutter面试题 - 知乎

- URL: https://zhuanlan.zhihu.com/p/1972128113094792934
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-observability`
- Headings: Flutter面试题; 推荐阅读; 面试官：swoole 的认识和强大之处你不知道？回去吧！！！; 在面试时用php+swoole编写了一个简易聊天室，面试官让我明天来上班！; PHP 互联网架构师成长之路*「swoole」终极指南; 你以为若依只是CRUD？我用它讲透了微服务架构，成功拿下P8 offer
- Excerpt: ​直答82消息99+私信创作中心Flutter面试题Flutter面试题Keep​关注她1 人赞同了该文章你好android的问题，其他的问android启动模式，应用启动时application调用几次android中handler相关，android中volatile关键字，android中三级缓存等。android中四大组件是什么计算机基础基本都问https和http区别，对称加密跟非对称加密，三次握手。Flutter 三棵树是什么，他们之间有什么关系Flutter中statelessWidget 和 statefulWidget 的区别和理解；﻿﻿﻿Flutter 中Future 和 Stream 的区别和应用场景；Flutter 中什么是Provider？Flutter 中 Provider的核心优势对DartFlutter 中State Management（如 Provider、Flutter 中Riverpod) , Flutter 的Animation.﻿﻿﻿Flutter 中late、问号注释符的区别；﻿﻿﻿Flutter 主流状态管理器的区别和原理；﻿﻿﻿讲讲Fl…

## 62. 4小时4面！Android 架构岗面经分享 - 知乎

- URL: https://zhuanlan.zhihu.com/p/1994575085374293651
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-client-state`, `cn-mobile-scaling-evolution`, `cn-mobile-design`
- Headings: 4小时4面！Android 架构岗面经分享; 前言; 一面：基础技术（JVM，多线程偏多）; 二面：TL; 三面：HRD; 四面：部门BOSS（管理技能与解决问题的闭环能力）; 总结：乐观接受; 推荐阅读
- Excerpt: ​直答82消息99+私信创作中心4小时4面！Android 架构岗面经分享首发于面试4小时4面！Android 架构岗面经分享AndroidPub​字节跳动 员工​关注他收录于 · 面试3 人赞同了该文章作者：橘子没了 http://juejin.cn/post/7221131955202736183前言此次面试一共4面4小时，中间只有几分钟间隔。对持续的面试状态考验还是蛮大的。关于面试的心态，保持悲观的乐观主义心态比较好。面前做面试准备时保持悲观，尽可能的做足准备。面后积极做复盘，乐观的接受最终结果。切忌急于下结论，哪怕面试当场明显感觉好或不好。快思考时我常会放大积极面信息而缩小负面影响，导致做了过于乐观的抉择，回来后或者隔一天以后再思考，这时候可以做到慢思考，通过复盘来下一个更为理智的决断。一面：基础技术（JVM，多线程偏多）问：说一下JVM的结构说了堆，方法区，线程栈三个块的介绍。这里漏掉了说太快漏掉了程序计数器跟本地方法栈，但在面试官特地的问的时候也正确回答了作用。问：volatile 的作用与实现原理用于变量修改时在多线程场景下保持修改的可见性，但并不能完全解决多线程并发修改…

## 63. android系统framework的几个新面试题目（涉及binder，input，SurfaceFlinger带答案） - 知乎

- URL: https://zhuanlan.zhihu.com/p/2027337582904649479
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-remote-state`
- Headings: android系统framework的几个新面试题目（涉及binder，input，SurfaceFlinger带答案）; 背景：; 问题1：; 系统中audioflinger和surfaceflinger作为独立的Native守护进程运行，而inputflinger与system_server进程绑定，为什么inputflinger不作为独立进程; 问题2：; surfaceflinger为什么要设置binder线程为4个; 问题3：; 请从binder客户端和binder驱动讲述一下binder机制中binder多线程的支持
- Excerpt: ​直答82消息99+私信创作中心android系统framework的几个新面试题目（涉及binder，input，SurfaceFlinger带答案）android系统framework的几个新面试题目（涉及binder，input，SurfaceFlinger带答案）勤奋小鸟​关注他1 人赞同了该文章背景：今天给大家分享几个学员朋友面试过程中带回来的几个新面试题，这些面试题目属于比较独特一些，一些不属于1+1=2直接有标准答案，但是需要对模块熟悉后有一些自己的理解和思考答出的开放性题目，比如问题1和问题2就属于这种，所以这种题目可能面试官自己也没有明确的面试答案哈，我这里也整理了一些答案，有的也有ai一些整理归纳功劳哈。问题1：系统中audioflinger和surfaceflinger作为独立的Native守护进程运行，而inputflinger与system_server进程绑定，为什么inputflinger不作为独立进程主要基于以下设计考量：事件分发的高实时性要求 Input事件（如触摸、按键）的处理对延迟极其敏感，需要快速响应并分发到应用进程。若inputflinger独…

## 64. Flutter 面试高频问题（附真实场景解析） - 知乎

- URL: https://zhuanlan.zhihu.com/p/2053877929273209985
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-security`
- Headings: Flutter 面试高频问题（附真实场景解析）; 第一部分：基础篇（但不要跳过）; 1.StatelessWidget和StatefulWidget的区别？; 2. 什么时候用setState？什么时候不用？; 3. Widget Tree、Element Tree 和 Render Tree 是什么？; 4. 什么是BuildContext？为什么重要？; 5. Hot Reload 和 Hot Restart 的区别？; 第二部分：状态管理
- Excerpt: ​直答82消息99+私信创作中心Flutter 面试高频问题（附真实场景解析）Flutter 面试高频问题（附真实场景解析）flutter开发精选公众号【flutter开发精选】 一个无聊的奶爸​关注他2 人赞同了该文章这里的每一个问题，都不是教科书定义，而是来自真实生产环境的答案。这些问题考察的不是背书能力，而是你在面对复杂业务时的架构判断力。第一部分：基础篇（但不要跳过）1.StatelessWidget和StatefulWidget的区别？真实场景：面试官指着商品卡片 UI 问：“这里你会用哪个？”‎StatelessWidget：无记忆，接收数据 -> 构建 UI -> 结束。‎StatefulWidget：持有 ‎State对象，状态可变，变化时触发重建。判断标准：仅展示名称和价格？StatelessWidget。带“加入购物车”开关，点击变色？StatefulWidget。经验之谈：过度使用StatefulWidget也不好，如果 Widget 不需要变化，就让它无状态。2. 什么时候用setState？什么时候不用？真实场景：“计数器只在一个页面内使用，你怎么管理？”用s…

## 65. 【前端面试】React 高频面试题：10 个核心知识点一次讲透 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2080792773725271889
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-error-ux`
- Headings: 【前端面试】React 高频面试题：10 个核心知识点一次讲透; 如果准备前端面试，React 基本是绕不开的。; 一、React 的核心思想是什么？为什么需要 Virtual DOM？; 二、React 中 State 发生变化之后，组件到底经历了什么？; Render Phase; Commit Phase; 三、React 为什么需要 Key？为什么不推荐使用数组下标？; 四、为什么 React 中不推荐直接修改 State 对象？
- Excerpt: ​直答82消息99+私信创作中心【前端面试】React 高频面试题：10 个核心知识点一次讲透【前端面试】React 高频面试题：10 个核心知识点一次讲透明尼苏达的微笑编程投资考公，都喜欢聊，也喜欢拉黑自视甚高但水平很低的喷子 无产阶级。编程，投资，考公，都喜欢聊，也喜欢拉黑自视甚高但水平很低的喷子。​关注他1 人赞同了该文章如果准备前端面试，React 基本是绕不开的。但 React 的面试题很多，真正高频的其实集中在几个核心概念：Virtual DOM、State 更新、Key、Hooks、组件性能优化、Context、Fiber。下面用 10 道面试题，把这些知识点快速串起来。一、React 的核心思想是什么？为什么需要 Virtual DOM？React 最核心的思想可以简单理解成：UI = f(state)也就是说，页面长什么样，不是我们手动操作 DOM 决定的，而是由当前的 State 决定。例如：function Counter() { const [count, setCount] = useState(0); return ( <button onClick={()…

## 66. flutter2025年社招面试经历 - 知乎

- URL: https://zhuanlan.zhihu.com/p/32974077591
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-observability`
- Headings: flutter2025年社招面试经历; flutter方面:; 推荐阅读; 推荐系统常见面试问题（更新中：1~11）; 消费者洞察/用户研究/市场研究岗位面试经验分享; 阿里6面，成功唬住面试官拿了26K，突然感觉软件测试面试貌似不太难...; 软件面试常见问题汇总
- Excerpt: ​直答82消息99+私信创作中心flutter2025年社招面试经历flutter2025年社招面试经历别说了先点菜吧时间是唯一的货币​关注15 人赞同了该文章 年后就在找flutter岗位，上月20号开始面试，投了24份简历，面了京东，美团，测测，北京几何，猫眼娱乐等8家公司，昨天有家公司给offer了不想面了就接了，应该还不错，是个独角兽。flutter开发能给到20k以上的公司没多少，出去面试才发现自己很多不会，后面面试倒是越来越顺利，不过一开始就面大厂导致面试比较差，京东最开始面完后其他部门又要了我几次简历，不过后面没有再邀面试了。 这些公司基本都进了二面，美团和猫眼每轮都会问道算法题，反转链表，求树最大k值，手写快排，二叉树层序遍历，倒是都是基础的，还好背了。测测app是全用flutter写的,问的全是flutter方面的，其他的会问我android还是ios哪边比较熟，其实问深了都不会哈哈，就一家做保险的上市公司主要做原生问的深基本都是android的问题，其他的问android启动模式，应用启动时application调用几次，handler相关，volatile关键字，…

## 67. Flutter开发者必备面试问题与答案01 - 知乎

- URL: https://zhuanlan.zhihu.com/p/3359636872
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`
- Headings: Flutter开发者必备面试问题与答案01; Flutter开发者必备面试问题与答案01; 视频; 前言; 正文; 1. StatelessWidget 和 StatefulWidget 在 Flutter 中有什么区别？; 2. 解释 Stateful Widget Lifecycle ？; 3. 什么是 Flutter tree shaking
- Excerpt: ​直答82消息99+私信创作中心Flutter开发者必备面试问题与答案01Flutter开发者必备面试问题与答案01独立开发者猫哥一枚独立开发者，专注 flutter 精品课程 。 一枚独立开发者，专注 flutter 精品课程 https://ducafecat.com。公众号 独立开发者猫哥 (ID: ducafecat-wx )​关注他8 人赞同了该文章Flutter开发者必备面试问题与答案01Flutter开发者必备面试问题与答案视频https://youtu.be/MtEhJSxO0schttps://www.bilibili.com/video/BV14V2bYSEb7/前言 原文 Flutter 完整面试问题及答案01 本文汇总了Flutter开发面试中常见的问题及详尽的答案，帮助开发者全面准备面试，提升求职成功率。这些问题和答案来自互联网上的不同资源，如 stackoverflow、medium 和其他 github 仓库。正文1. StatelessWidget 和 StatefulWidget 在 Flutter 中有什么区别？在 Flutter 中，Statele…

## 68. Android FrameWork 面试整合题集 - 知乎

- URL: https://zhuanlan.zhihu.com/p/354683883
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`
- Headings: Android FrameWork 面试整合题集; 1.如何对 Android 应用进行性能分析; 2.什么情况下会导致内存泄露？; 3.如何避免 OOM 异常？; 4.Android 中如何捕获未捕获的异常; 5.ANR 是什么？怎样避免和解决 ANR（重要）; 6.Android 线程间通信有哪几种方式; 7.Devik 进程，linux 进程，线程的区别
- Excerpt: ​直答82消息99+私信创作中心Android FrameWork 面试整合题集首发于移动端开发技术探索Android FrameWork 面试整合题集小帅给大家分享我从业多年的理解和看法，也为大家解答疑惑，带领小白从零基础开始了解并喜欢这个技术行业。​关注收录于 · 移动端开发技术探索3 人赞同了该文章1.如何对 Android 应用进行性能分析android 性能主要之响应速度 和UI刷新速度。可以参考博客：Android系统性能调优工具介绍首先从函数的耗时来说，有一个工具TraceView 这是androidsdk自带的工作，用于测量函数耗时的。UI布局的分析，可以有2块，一块就是Hierarchy Viewer 可以看到View的布局层次，以及每个View刷新加载的时间。这样可以很快定位到那块layout & View 耗时最长。还有就是通过自定义View来减少view的层次。2.什么情况下会导致内存泄露？内存泄露是个折腾的问题。什么时候会发生内存泄露？内存泄露的根本原因：长生命周期的对象持有短生命周期的对象。短周期对象就无法及时释放。I. 静态集合类引起内存泄露主要是hash…

## 69. 阿里、字节：一套高效的iOS面试题 - 知乎

- URL: https://zhuanlan.zhihu.com/p/359265073
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-security`
- Headings: 阿里、字节：一套高效的iOS面试题; 简述; runtime相关问题; 结构模型; 内存管理; 其他; NSNotification相关; Runloop & KVO
- Excerpt: ​直答82消息99+私信创作中心阿里、字节：一套高效的iOS面试题阿里、字节：一套高效的iOS面试题iOS鑫公众号：编程大鑫​关注他8 人赞同了该文章简述runtime相关问题runtime是iOS开发最核心的知识了，如果下面的问题都解决了，那么对runtime的理解已经很深了。 runtime已经开源了，这有一份别人调试好可运行的源码objc-runtime，也可以去官网找objc4结构模型介绍下runtime的内存模型（isa、对象、类、metaclass、结构体的存储信息等）为什么要设计metaclassclass_copyIvarList & class_copyPropertyList区别class_rw_t 和 class_ro_t 的区别category如何被加载的,两个category的load方法的加载顺序，两个category的同名方法的加载顺序category & extension区别，能给NSObject添加Extension吗，结果如何消息转发机制，消息转发机制和其他语言的消息机制优劣对比在方法调用的时候，方法查询-> 动态解析-> 消息转发 之前做了什么I…

## 70. 12个iOS技术面试题及答案总结 - 知乎

- URL: https://zhuanlan.zhihu.com/p/360091026
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-design`
- Headings: 12个iOS技术面试题及答案总结; 推荐阅读; 2021年最全iOS 面试题汇总（清晰易懂）; iOS 67 个必知面试问题！; 2020年 面向高级开发人员的 iOS面试问题; Android 面试那些事儿
- Excerpt: ​直答82消息99+私信创作中心12个iOS技术面试题及答案总结12个iOS技术面试题及答案总结iOS鑫公众号：编程大鑫​关注他3 人赞同了该文章这篇文章给大家总结了在iOS面试的时候可能会遇到的12个技术面试题，以及这些面试题但答案，这些答案只是给大家一些参考，大家可以再结合自己理解进行回答，有需要的朋友们下面来一起看看吧。前言随着移动互联网科技不断的发展和创新，如今无论是公司还是开发者或设计师个人而言，面试都是一项耗时耗钱的项目，而面对iOS开发者及设计师在面试时可能会遇到的问题进行了筛选与汇总。下面我们一起来一下看看吧。一、如何绘制UIView?绘制一个UIView最灵活的方法就是由它自己完成绘制。实际上你不是绘制一个UIView，而是子类化一个UIView并赋予绘制自己的能力。当一个UIView需要执行绘制操作时，drawRect：方法就会被调用，覆盖此方法让你获得绘图操作的机会。当drawRect：方法被调用，当前图形的上下文也被设置为属于视图的图形上下文，你可以使用Core Graphic或者UIKit提供的方法将图形画在该上下文中。二、什么是MVVM？主要目的是什么？优点…

## 71. iOS面试题系列之大厂offer—拿下（必看） - 知乎

- URL: https://zhuanlan.zhihu.com/p/365056028
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-scaling-evolution`, `cn-mobile-error-ux`
- Headings: iOS面试题系列之大厂offer—拿下（必看）; 推荐阅读; Apple面试宝典 - HR,电面,Onsite 准备建议; 芬哥谈外企系列（十一）苹果公司的面试问题（制造工程师）; 去苹果面试是怎么样的体验; DFX实战：苹果APPLE 和IDEO的面试（PD/产品设计师，ME/结构设计师)
- Excerpt: ​直答82消息99+私信创作中心iOS面试题系列之大厂offer—拿下（必看）iOS面试题系列之大厂offer—拿下（必看）ios小袁君​关注17 人赞同了该文章一：面试题注意事项 （面试官角度） 我们很多iOS面试官在招聘的时候，很多都是直接在网上找一份iOS面试题就开始面试了！（ 偷懒 ）而我觉得这是一个很错误的做法。网上很多面试题的确不错，但是这样招聘过来的iOS开发人员不一定是非常优秀的，可能是背的面试题，也可能是贵公司的面试题泄漏，导致iOS求职者表现非常好！ 1：面试题可以网上获取，但是我希望面试官认真对待，希望能够结合你们的公司实际开发，落地到面试题 （这样也就避免人家吐槽，面试造 ，开发拧 ）2：面试题可以适当变动。根据求职者的简历情况，来变动面试题！有的简历不错的，可以适当调难一些。刚好在你的招聘及格线的求职者可以适当降低要求（毕竟要去不一样，后面薪资以及培养方向也会不一样）3：根据贵公司的状况也考虑：要不要笔试！笔试无好坏，只是一轮刷选，能够帮你适当刷掉一部分不符合你要求的iOS开发人员！但是贵公司招聘情况很不理想，我觉得可以反思：是不是笔试太难，笔试题目过多...…

## 72. Flutter开发者必备面试问题与答案04 - 知乎

- URL: https://zhuanlan.zhihu.com/p/4352686296
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-client-state`, `cn-mobile-observability`
- Headings: Flutter开发者必备面试问题与答案04; Flutter开发者必备面试问题与答案04; 视频; 前言; 正文; 31. as 、show 和 hide 在 import 语句中的区别是什么？; 32. TextEditingController 的作用是什么？; 33. 为什么我们在 Listview 中使用 Reverse 属性？
- Excerpt: ​直答82消息99+私信创作中心Flutter开发者必备面试问题与答案04Flutter开发者必备面试问题与答案04独立开发者猫哥一枚独立开发者，专注 flutter 精品课程 。 一枚独立开发者，专注 flutter 精品课程 https://ducafecat.com。公众号 独立开发者猫哥 (ID: ducafecat-wx )​关注他3 人赞同了该文章Flutter开发者必备面试问题与答案04Flutter开发者必备面试问题与答案04视频https://www.bilibili.com/video/BV1zqynY5E1g/https://youtu.be/GztdZKomCDs前言 原文 Flutter 完整面试问题及答案04 本文是 flutter 面试问题的第四讲，高频问答 10 题。正文31. as 、show 和 hide 在 import 语句中的区别是什么？在 Flutter（以及 Dart）中，as、show 和 hide 是用于 import 语句的关键字，帮助开发者管理命名空间和导入的符号。下面是它们的区别和使用场景：as功能：用于为导入的库提供一个别名。使…

## 73. Flutter开发者必备面试问题与答案06 - 知乎

- URL: https://zhuanlan.zhihu.com/p/5218590356
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-security`
- Headings: Flutter开发者必备面试问题与答案06; Flutter开发者必备面试问题与答案06; 视频; 前言; 正文; 51. 定义什么是 App State ？; 52. Flutter 中可用的两种类型 Streams 是什么？; 53. 你对 Dart Isolates 了解多少？
- Excerpt: ​直答82消息99+私信创作中心Flutter开发者必备面试问题与答案06Flutter开发者必备面试问题与答案06独立开发者猫哥一枚独立开发者，专注 flutter 精品课程 。 一枚独立开发者，专注 flutter 精品课程 https://ducafecat.com。公众号 独立开发者猫哥 (ID: ducafecat-wx )​关注他8 人赞同了该文章Flutter开发者必备面试问题与答案06Flutter开发者必备面试问题与答案06视频https://youtu.be/a1NAfSQrpIghttps://www.bilibili.com/video/BV1g71KYREBN/前言<blockquote data-pid="ae4cJ0X4"> 原文 Flutter 完整面试问题及答案06 本文是 flutter 面试问题的第六讲。正文51. 定义什么是 App State ？在 Flutter 中，App State（应用状态）指的是应用在运行时的所有数据和信息，这些数据可以影响应用的外观和行为。App State 包括用户输入、界面状态、网络请求的结果、应用设置等。理解和…

## 74. 腾讯移动端架构师面试复盘 - 知乎

- URL: https://zhuanlan.zhihu.com/p/556199532
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-scaling-evolution`
- Headings: 腾讯移动端架构师面试复盘; 推荐阅读; 架构师之路-创业互联网公司如何搭建自己的技术架构; 软件测试面试题-如何区分是前端的bug还是后端的bug; 15+ 人团队的前端体系架构应该如何管理？; 腾讯Java后端一面，被速通了！
- Excerpt: ​直答82消息99+私信创作中心腾讯移动端架构师面试复盘腾讯移动端架构师面试复盘知行合一天道酬勤 码农一枚​关注他腾讯安卓架构师面试官问到 "从零开始设计一个高效能的组件化开发框架"当时回答了路由的实现、service接口通信的实现、组件生命周期的注入。。。 不过面试官似乎不满意。重新梳理下移动端组件化框架相关的知识。组件化是什么有人人认为我们去把一些可以抽象出来的通用的功能模块比如网络库、本地数据存储等等封装出来，以三方库的形式提供给 App 的开发者，这样就算是组件化的开发，严格上来讲，这只能算功能模块的组件化，移动端整体架构的组件化，除了提供功能模块的组件化，更多的是将 App 的总体业务拆分成不同的业务模块，去实现各个业务模块间的解耦合，甚至包括业务模块和主工程文件之间的解耦合，最终实现业务模块的分布式开发，以及业务模块级别的代码共享。“业务模块化”这个定义相对“组件化”更合适一些，组件强调物理拆分，以便复用，模块强调逻辑拆分，以便解耦组件化架构总体方案在 App 项目开发中，如果项目比较小，普通的单工程架构就可以满足大多数需求了，但是像大型项目，或者公司 App 数量越来越多…

## 75. Android Framework基础面试必问习题~ - 知乎

- URL: https://zhuanlan.zhihu.com/p/641632776
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-design`
- Headings: Android Framework基础面试必问习题~; AMS; 1.什么是 AMS？; 2.AMS 主要职责是什么？; 3.Android 中的四种组件分别是什么？; 4.Activity 的启动过程是怎样的？; 5.Service 的生命周期是怎么样的？; 6.AMS 如何管理应用程序进程的优先级？
- Excerpt: ​直答82消息99+私信创作中心Android Framework基础面试必问习题~首发于程序员百晓生Android Framework基础面试必问习题~OpenHarmony小瓜​关注收录于 · 程序员百晓生3 人赞同了该文章AMS下面是一些可能会被问到的 Android Framework 中 Activity Manager Service (AMS) 相关的面试题：1.什么是 AMS？AMS 是 Android framework 中的一个系统进程，它负责管理应用程序生命周期，处理应用程序间的交互和协调不同组件之间的启动和销毁。2.AMS 主要职责是什么？AMS 的主要职责包括：处理应用程序进程的创建、启动、调度和销毁；管理应用程序之间的交互，如 Activity、Service、Broadcast 等组件之间的启动和协调；进行应用程序进程的优先级管理，确保系统资源的有效分配。3.Android 中的四种组件分别是什么？Android 中的四种组件分别是：Activity、Service、BroadcastReceiver 和 ContentProvider。4.Activit…

## 76. 2024全套Android面试题【附答案】 - 知乎

- URL: https://zhuanlan.zhihu.com/p/696358093
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`
- Headings: 2024全套Android面试题【附答案】; 金三银四已经接近尾声了，朋友，你还在池子里泡着吗？还没有被捞上来吗？ 今天给学习Android的朋友分享一些Android常见的面试题，希望能够帮助大家成功拿到offer，毕竟金三银四都要过完了，还没有工作的朋友得焦头烂额了吧？ 那就赶紧背一背面试题吧！; 第1章 算法和数据结构面试题汇总; 第2章 Java核心基础面试题汇总; 第3章 Java深入泛型与注解面试题汇总; 第4章 Java并发编程面试题汇总; 第5章 Java虚拟机原理面试题汇总; 第6章 Java反射类加载与动态代理面试题汇总
- Excerpt: ​直答82消息99+私信创作中心2024全套Android面试题【附答案】2024全套Android面试题【附答案】码到成功只要还有一根头发还在，我就会继续当程序员 专注移动开发​关注他19 人赞同了该文章金三银四已经接近尾声了，朋友，你还在池子里泡着吗？还没有被捞上来吗？ 今天给学习Android的朋友分享一些Android常见的面试题，希望能够帮助大家成功拿到offer，毕竟金三银四都要过完了，还没有工作的朋友得焦头烂额了吧？ 那就赶紧背一背面试题吧！第1章 算法和数据结构面试题汇总1.1 请说一说HashMap，SparseArrary原理，SparseArrary相比HashMap的优点、ConcurrentHashMap如何实现线程安全？1.2 请说一说HashMap原理，存取过程，为什么用红黑树，红黑树与完全二叉树对比，HashTab、concurrentHashMap，concurrent包里有啥? 1.3 请说一说hashmap put()底层原理,发生冲突时，如何去添加(顺着链表去遍历，挨个比较key值是否一致，如果一致，就覆盖替换，不一致遍历结束后，插入该位置) ？…

## 77. 2024企业常见174道Android面试题【附答案】 - 知乎

- URL: https://zhuanlan.zhihu.com/p/697678905
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-remote-state`, `cn-mobile-security`
- Headings: 2024企业常见174道Android面试题【附答案】; 金三银四已经过了，大家的面试成果也差不多尘埃落定了。我收集了一些大厂的面试真题。在这里和大家分享一下。; 总结; 推荐阅读; 【面试篇】测试开发面试题大全（持续更新+附答案）; 浅谈一些软件测试的面试题; 让你至少拿2份offer的软件测试面试题来了（100题带标准答案）; 如何准备好一场软件测试面试?
- Excerpt: ​直答82消息99+私信创作中心2024企业常见174道Android面试题【附答案】2024企业常见174道Android面试题【附答案】码到成功只要还有一根头发还在，我就会继续当程序员 专注移动开发​关注他4 人赞同了该文章金三银四已经过了，大家的面试成果也差不多尘埃落定了。我收集了一些大厂的面试真题。在这里和大家分享一下。1、SD卡 2、Android的数据储存方式 3.BroadcastReceiver4.sp频繁操作会有什么后果?sp能存多少数据? 5.dvm与jvm的区别 6.ART 7.Activity的生命周期 8.Application能不能启动Activity 9.Activity的状态都有哪些 10.横竖屏切换时Activity的生命周期 11.如何设置activity成窗口样式 12.Activity的启动方式 13.Service的生命周期 14.IntentService 15.Fragment和Activity的onCreateOptionsMenu 16.Service的onStartCommand有几种返回值 17.Service的onRebind什么…

## 78. Flutter 面试八股之深入理解 Dart 异步实现机制 - 知乎

- URL: https://zhuanlan.zhihu.com/p/705018822
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`
- Headings: Flutter 面试八股之深入理解 Dart 异步实现机制; isolate; isolate & isolate group; isolate & Thread; isolate & Runner; 事件队列; Timer; 最后
- Excerpt: ​直答82消息99+私信创作中心Flutter 面试八股之深入理解 Dart 异步实现机制首发于AI 跨平台之家Flutter 面试八股之深入理解 Dart 异步实现机制恋猫​开源项目《GSYVideoPlayer》 作者​关注他收录于 · AI 跨平台之家16 人赞同了该文章为什么写这一篇内容？因为在此之前关于 《面试题里有意思的异步问题》 的文章收到一些「问题」，但是解释这些「问题」并不是“三言两语”就可以说清，所以干脆做一篇完整解析，相信本篇可以帮助你从头到尾理清 Flutter 里 Dart 的完整异步实现。⚠️本篇内容可能较多，基于 Flutter 3.22+ 和 Dart 3.4+，请耐心品尝。isolate如果要解释 Dart 里的异步机制，就不得不提到 isolate(隔离)，基本要全面理解异步，都需要从 isolate 作为入口，因为 Dart VM 中的 Dart 代码都是运行在某个 isolate 里面，比如我们入口的 main 就是运行在 root isolate 里，也是我们 Dart 代码的「主线程」，Dart 代码在一个 isolate 里是「单线程模型」…

## 79. React Native 面试题及答案 - 知乎

- URL: https://zhuanlan.zhihu.com/p/708295090
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-error-ux`
- Headings: React Native 面试题及答案; 1. 什么是 React Native？; 2. React Native 与 React 有何不同？; 3. React Native 的核心组件有哪些？; 4. React Native 如何处理样式？; 5. 在 React Native 应用中如何处理导航？; 6. React Native 中的生命周期方法有哪些？; 7. 在 React Native 应用中如何管理状态？
- Excerpt: ​直答82消息99+私信创作中心React Native 面试题及答案React Native 面试题及答案小杨IT 农民工​关注他22 人赞同了该文章1. 什么是 React Native？回答：React Native 是 Facebook 创建的一个开源框架，用于使用 JavaScript 和 React 构建移动应用程序。它允许开发者使用单一代码库创建适用于 iOS 和 Android 平台的应用程序。2. React Native 与 React 有何不同？回答：React 是一个用于构建网页应用用户界面的库，而 React Native 是一个用于构建原生移动应用程序的框架。React Native 使用原生组件和 API 来渲染应用，而 React 使用 HTML 和 CSS。3. React Native 的核心组件有哪些？回答：React Native 的一些核心组件包括：View：一个支持布局和样式的容器。Text：用于显示文本。Image：用于显示图片。ScrollView：一个可以容纳多个组件和视图的滚动容器。FlatList：一个高效渲染大量数据列表的接口。4…

## 80. 最新最全阿里巴巴，今日头条，腾讯Flutter面试真题全解析(狂虐不止) - 知乎

- URL: https://zhuanlan.zhihu.com/p/96498874
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-design`
- Headings: 最新最全阿里巴巴，今日头条，腾讯Flutter面试真题全解析(狂虐不止); 阿里巴巴，今日头条，腾讯Flutter面试真题全解析。你只有去过大厂，才知道大厂的面试有多难，这个难度不是你能够想象得到的。所以说如果想去做这方面的工作，建议把以下内容好好准备一下（其实也就是多看一些framework的源码就好了，没事多看源码基本OK）。这些问题来自于阿里巴巴，今日头条，腾讯Flutter面试，希望大家都可以来看看。祝大家面试顺利。; 推荐阅读; 腾讯阿里算法面经+为什么开始写作; 【收藏】2020 头条、阿里、腾讯测试开发面试题; 2017年阿里、腾讯前端实习面试总结; 5面阿里，终获offer的面试题，看看自己会几题？
- Excerpt: ​直答82消息99+私信创作中心最新最全阿里巴巴，今日头条，腾讯Flutter面试真题全解析(狂虐不止)首发于Flutter&Dart从入门到实战最新最全阿里巴巴，今日头条，腾讯Flutter面试真题全解析(狂虐不止)AWeiLoveAndroid前华为技术专家，专注于性能优化,架构设计和跨平台技术研究。 前华为技术专家，公众号Flutter那些事，专注于性能优化,架构设计和跨平台技术研究。​关注他收录于 · Flutter&Dart从入门到实战17 人赞同了该文章阿里巴巴，今日头条，腾讯Flutter面试真题全解析。你只有去过大厂，才知道大厂的面试有多难，这个难度不是你能够想象得到的。所以说如果想去做这方面的工作，建议把以下内容好好准备一下（其实也就是多看一些framework的源码就好了，没事多看源码基本OK）。这些问题来自于阿里巴巴，今日头条，腾讯Flutter面试，希望大家都可以来看看。祝大家面试顺利。为什么使用Flutter?(Flutter的特点)Flutter和RN的对比。说一下Hot Reload，Hot Restart，热更新三者的区别和原理。Flutter是如何做到…

## 81. Vue2基于天地图实现离线地图应业务需求变更，需要在内网使用地图并实现打点等功能，由于无法直接使用外网天地图资源，基于项 - 掘金

- URL: https://juejin.cn/post/7397639310721777698
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-error-ux`
- Headings: 首次登录 / 注册免费领取; Vue2基于天地图实现离线地图
- Excerpt: Vue2基于天地图实现离线地图 uuna 2024-08-01 4,135 阅读4分钟 关注 应业务需求变更，需要在内网使用地图并实现打点等功能，由于无法直接使用外网天地图资源，基于项目现有代码做调整。需要将天地图瓦片资源下载到内网服务器，并且将天地图JavaScript API指向到内网服务器，实现在内网使用天地图相关功能。此文章仅作为前端开发、调试过程记录。 1.下载对应天地图api等资源文件并引入 api.js文件下载地址：api.tianditu.gov.cn/api?v=4.0&t…您的密钥 （密钥通过天地图官网开发资源中注册、申请获得） tianditu4.0.css文件下载地址：api.tianditu.gov.cn/v4.0/css/ti… components.js文件下载地址：api.tianditu.gov.cn/v4.0/compon… 将以上三个文件放置在项目对应的public文件夹下，并对api文件内容做相应的修改： 定义天地图瓦片资源地址 api.js 代码解读复制代码// 为了方便本地开发、调试，前期自行搭建瓦片资源服务（文章后续有记录瓦片下载及服务搭建…

## 82. Android 组件化模块化实践一、背景 随着项目逐渐扩展，业务功能越来越多，代码量越来越多，开发人员数量也越来越多。此 - 掘金

- URL: https://juejin.cn/post/7210299613973381178
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-feature-flags`, `cn-mobile-scaling-evolution`
- Headings: 首次登录 / 注册免费领取; Android 组件化模块化实践; 一、背景; 二、组件化的理解; 2.1 模块化; 2.2 组件化介绍 — 优势及架构; 2.3 组件化开发的问题点; 三、组件独立调试
- Excerpt: Android 组件化模块化实践 路不平 2023-03-14 897 阅读24分钟 关注 一、背景 随着项目逐渐扩展，业务功能越来越多，代码量越来越多，开发人员数量也越来越多。此过程中，你是否有过以下烦恼？ 项目模块多且复杂，编译一次要5分钟甚至10分钟？太慢不能忍？ 改了一行代码 或只调了一点UI，就要run整个项目，再忍受一次10分钟？ 合代码经常发生冲突？很烦？ 被人偷偷改了自己模块的代码？很不爽？ 做一个需求，发现还要去改动很多别人模块的代码？ 别的模块已实现的类似功能，自己要用只能去复制一份代码再改改？ “这个不是我负责的，我不管”，代码责任范围不明确？ 只做了一个模块的功能，但改动点很多，所以要完整回归测试？ 做了个需求，但不知不觉导致其他模块出现bug？ 如果有这些烦恼，说明你的项目需要进行 组件化 了。 二、组件化的理解 2.1 模块化 在介绍组件化之前，先说说模块化。我们知道在Android Studio中，新建工程默认有一个App module，然后还可以通过File->New->New Module 新建module。那么这里的“module” 实际和我们说的“…

## 83. Android经典面试题之组件化原理、优缺点、实现方法？组件化的原理 组件化是一种软件架构设计方法，它将复杂的应用程序分 - 掘金

- URL: https://juejin.cn/post/7417227816162508812
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-feature-flags`, `cn-mobile-scaling-evolution`
- Headings: 首次登录 / 注册免费领取; Android经典面试题之组件化原理、优缺点、实现方法？; 组件化的原理; 组件化的优点; 组件化的缺点; 实现方式; 具体的实现细节; 总结
- Excerpt: Android经典面试题之组件化原理、优缺点、实现方法？ AntDream 2024-09-23 880 阅读3分钟 专栏： Android面试锦集 关注 本文首发于公众号“AntDream”，欢迎微信搜索“AntDream”或扫描文章底部二维码关注，和我一起每天进步一点点 组件化的原理 组件化是一种软件架构设计方法，它将复杂的应用程序分解为更小、更易于管理的模块或组件。在Android开发中，组件化允许开发者将应用分割成独立的、可复用的模块，每个模块封装特定的功能。 组件化的优点 提高开发效率：团队成员可以并行开发不同的组件，减少等待时间。 增强代码可维护性：每个组件负责特定的功能，代码更清晰，易于维护。 便于测试：可以针对单个组件进行单元测试和集成测试。 支持热修复和热更新：不需要发布新版本，就可以修复bug或添加新功能。 提高代码复用性：独立的组件可以在不同的项目中重用。 组件化的缺点 增加架构设计复杂度：需要在项目初期进行良好的架构规划。 组件间通信成本：需要设计合理的通信机制，如接口定义和数据传递。 依赖管理复杂：需要管理组件之间的依赖关系，避免循环依赖。 构建时间可能增加：…

## 84. Android模块化与组件化--多模块区分编译有时我们一个项目中存在多个产品形态，且不同产品需要不同的编译环境，这是模块 - 掘金

- URL: https://juejin.cn/post/6844903454922522631
- Skill hints: `cn-mobile-scaling-evolution`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; Android模块化与组件化--多模块区分编译
- Excerpt: Android模块化与组件化--多模块区分编译 墨镜猫 2016-11-26 4,549 阅读2分钟 关注 模块化与组件化--多模块区分编译 示例地址：github.com/JackyAndroi…Android-Architecture-Fairy开源项目重点分析主流技术与架构设计，欢迎star 有时我们一个项目中存在多个产品形态，且不同产品需要不同的编译环境，这是模块化组件化的基础。最普通的情况便是在主模块里面加入渠道统计，但此时如果我们有多个Library，多种产品形态的主模块需要编译多种产品形态的Library，怎么办？先看下官方文档如下： By default a library only publishes its release variant. This variant will be used by all projects referencing the library, no matter which variant they build themselves. This is a temporary limitation due to Gradle limita…

## 85. Android 开发: 由模块化到组件化(一)当你看到这的时候, 想必心理一阵恶寒: 模块化? 组件化? 到底是什么鬼? - 掘金

- URL: https://juejin.cn/post/6844903457082572814
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-client-state`, `cn-mobile-scaling-evolution`, `cn-mobile-error-ux`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; Android 开发: 由模块化到组件化(一); 模块化和组件化; 模块化; 组件化; 模块化 vs 组件化; 组件化优缺点; 进军Android 项目
- Excerpt: Android 开发: 由模块化到组件化(一) 江湖人称小白哥 2016-12-15 6,268 阅读14分钟 关注 在Android SDK一文中，我们谈到模块化和组件化，现在我们来聊聊组件化开发。 以下高能,请做好心理准备,看不懂请发私信来交流.接下来还是先喊口号: 每天点我,点我,不要倒数第一 每天点我,点我,不要倒数第二 每天点我,点我,不要倒数第三 模块化和组件化 模块化 组件化不是个新概念,其在各行各业都一直备受重视.至于组件化什么时候在软件工程领域提出已经无从考究了,不过呢可以确认的是组件化最早应用于服务端开发,后来在该思想的指导下,前端开发和移动端开发也产生各自的开发方式. 在了解组件化之前,先来回顾下模块化的定义 Modular programming is a software design technique that emphasizes separating the functionality of a program into independent, interchangeable modules, such that each contains ever…

## 86. 哇牛叉学院之基于 VoiceOver 的移动端无障碍阅读访问本文作者：张鑫旭。基于 VoiceOver 的移动端无障碍阅 - 掘金

- URL: https://juejin.cn/post/6844903616327712775
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-a11y`
- Headings: 首次登录 / 注册免费领取; 哇牛叉学院之基于 VoiceOver 的移动端无障碍阅读访问; 先了解一些 ARIA 无障碍和 VoiceOver 的基本知识; 基于 VoiceOver 的移动端无障碍阅读访问实战; VoiceOver 下无障碍访问基础特性; 二. 对于替换元素; 三. 交互与 aria; Aria 交互启示
- Excerpt: 哇牛叉学院之基于 VoiceOver 的移动端无障碍阅读访问 阅文前端团队 2018-06-04 1,081 阅读22分钟 关注 阅文前端团队 前端工程师 @上海阅文信息技术有限公司 原文链接： zhuanlan.zhihu.com 本文作者：张鑫旭本集出场人物：米亚、起床气、5号、阿力、软大特别感谢：馒头原创声明：本文为阅文前端团队 YFE 成员出品，请尊重原创，转载请联系公众号 ( id: yuewen_YFE ) 获取授权，并注明作者、出处和链接。 今日，学院布置了一个新任务，要去佘山拜访一位名为『飞天蝙蝠』的前辈，亲自上门取一件重要的宝物。并特别指定了『米亚』『起床气』『5号』三个感知型同学前往，同时安排『阿力』一同前往，保护诸位同学以及宝物的安全护送。至于这个宝物是什么，上面并没有明说，只是说到了那里自然就会知道。 按照地图指引，穿过眉公钓鱼矶，黄巢洞，远远就看到一座古味浓郁的联排建筑，走近一看，『飞天山庄』，哈，就是这里，正要敲门，突然就传来缓慢但略显尖利的声音：「来着何人？」 「前辈你好，我们是『哇牛叉学院』的学生，过来拜访前辈，顺便取一件宝物。」 「亮出凭证。」 『米亚…

## 87. Android无障碍服务（AccessibilityService）开发框架-AssistsAssists Androi - 掘金

- URL: https://juejin.cn/post/7264764531179241484
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-a11y`
- Headings: 首次登录 / 注册免费领取; Android无障碍服务（AccessibilityService）开发框架-Assists; Assists; Android无障碍服务能做什么; Assists开发框架能做什么; 快速开始; 添加依赖; 主模块AndroidManifest.xml中注册服务
- Excerpt: Android无障碍服务（AccessibilityService）开发框架-Assists lqven 2023-08-08 1,973 阅读2分钟 关注 Assists Android无障碍服务（AccessibilityService）开发框架，快速开发复杂自动化任务、远程协助、监听等 Android无障碍服务能做什么 利用Android无障碍服务可以开发一些Android系统内的自动化任务，比如经典的微信自动抢红包、支付宝蚂蚁森林自动浇水、芭芭农场自动施肥等 还可以开发远程协助功能，市面上向日葵等一些远程协助功能就是利用无障碍服务和投屏权限开发的 还能开发一些拓客、引流、营销系统，抖音自动点赞评论、微博自动转发评论关注等 总之，利用Android的无障碍服务可以开发各种自动化的任务或者界面信息监听、远程协助等 Assists开发框架能做什么 按照Google官方文档继承实现的无障碍服务，对于复杂的自动化任务，不仅代码逻辑实现不清晰，后期的修改维护也会很头疼，所以在实践过程中实现了这个框架 在这个框架下开发Android无障碍服务业务可以让你的业务开发更加快速、逻辑更加健壮且容易…

## 88. 构建离线优先的 React 应用上个月完全使用 React Native 开发的石墨文档 iOS App 上线了，这里分 - 掘金

- URL: https://juejin.cn/post/6844903481526976525
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-error-ux`
- Headings: 首次登录 / 注册免费领取; 构建离线优先的 React 应用; 拥抱离线优先; SOS：离线优先的应用实践; 懒加载模式; 总结与扩展阅读
- Excerpt: 构建离线优先的 React 应用 jouryck 2017-06-15 1,535 阅读9分钟 关注 原文链接： zhuanlan.zhihu.com 长久以来，在开发移动端应用（包括 Web 应用，以下简称「应用」）时，我们习惯性地将「离线」当作一种错误来对待。作为应用的创建者，我们在越来越稳定和快速的办公网络下设计和开发着这些应用，渐渐地对那些做不到时刻在线的用户们失掉了同理心。实际上这些「掉了线」的用户离我们并不远，他们也许是通勤路上不得不挤进没有信号的地铁中的上班族，也许是喜欢拿着手机跑进 Wi-Fi 鞭长莫及的厕所蹲马桶的游戏玩家。他们在我们身边，他们就是我们。 前些年移动优先（Mobile First）的概念喊得火热，而移动的网络往往是不稳定的，渐进式网页应用 （Progressive Web Apps）概念顺理成章地流行了起来，越来越多的应用提供了对离线的支持。这样的事实使得我们重新思考「离线」对于应用来讲到底是什么。 拥抱离线优先 作为一款主打文档记录的办公产品，提供离线支持对于石墨文档来说意义非常大。然而不同的用户有着不同的使用场景，每种使用场景又会产生不同的离线操作…

## 89. Android无障碍：通过Java设置contentDescription （GridView item）由于现在使用智 - 掘金

- URL: https://juejin.cn/post/6844903795399327751
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-a11y`
- Headings: 首次登录 / 注册免费领取; Android无障碍：通过Java设置contentDescription （GridView item）; 为什么要设置 contentDescription; 最简单的方法：直接在xml中声明; 使用Java设置
- Excerpt: Android无障碍：通过Java设置contentDescription （GridView item） 曦璞维一 2019-03-12 3,344 阅读2分钟 关注 为什么要设置 contentDescription 由于现在使用智能设备的人越来越多，需求也越来越多样化。根据统计，目前我国有1700多万视障人士，意味着平均每81人中就有一位视障人士可能会在使用互联网服务时遇到困难。Android的无障碍设计就是针对视觉障碍人士，如果用户在设备的辅助功能中开启无障碍服务——比如 TalkBack，它就能够读取屏幕上的文本信息并将其转化为语音提示以达到无障碍。 但是 Image 之类的图形是无法像文本一样的被朗读出来的，所以我们需要为图片添加 contentDescription，使图片具有可读性。 最简单的方法：直接在xml中声明 以 ImageView 为例，对于普通的控件我们可以直接在 xml 中定义其 contentDescription 属性 代码解读复制代码<ImageView android:id="@+id/image" android:layout_width="@d…

## 90. 关于无障碍可访问性你需要了解网络无障碍俗称可访问性，英文accessibility，简称[a11y]。 Accessib - 掘金

- URL: https://juejin.cn/post/6844903991218798606
- Skill hints: `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-a11y`, `cn-mobile-error-ux`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; 关于无障碍可访问性你需要了解; 一、什么是无障碍; 二、如何支持无障碍; 1、评测标准; 2、具备能力; 三、无障碍如何修复; 1、结构语义化
- Excerpt: 关于无障碍可访问性你需要了解 方凳雅集 2019-11-10 1,794 阅读5分钟 关注 一、什么是无障碍 1、名词解释 网络无障碍俗称可访问性，英文accessibility，简称[a11y]。 Accessible Rich Internet Applications (ARIA) 是能够让残障人士更加便利的访问 Web 内容和使用 Web 应用的一套机制。 W3C Web Accessibility Initiative (WAI) 互联网针对无障碍推出指导纲领。 2、全球 76 亿人中，互联网人口突破44.3亿。联合国残疾人调查世界上10%的人口即七亿六千万是残疾人。他们是世界上最大的少数群体。网络的伟大性在于，突破地域限制，人人可以通过畅游网络带来的生活便利，每一个人都应平等享受科技的便利。 互联网将近4亿五千万残疾用户。2018年facebook的65岁及以上的老人用户增长了20％。 根据中国互联网状况统计，网民规模达到8.29亿,中国65岁以上老人1.3亿，视障者1300万，听障者2000万，读写障碍人士7000万。 3、使网站有可访问性是强制做法，同时它也是一些国家法…

## 91. 现代化 Android 开发：组件化与模块化的抉择再复杂的东西，也是由一个个的零件慢慢组装起来的。我们要有蓝图，然后为实 - 掘金

- URL: https://juejin.cn/post/7248606482026725434
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-networking`, `cn-mobile-observability`, `cn-mobile-scaling-evolution`
- Headings: 首次登录 / 注册免费领取; 现代化 Android 开发：组件化与模块化的抉择; 组件化; 模块化; 动态化、插件化; 最后
- Excerpt: 现代化 Android 开发：组件化与模块化的抉择 古哥E下 2023-06-25 4,544 阅读7分钟 关注 本文为现代化 Android 开发系列文章第四篇。 完整目录为： 现代化 Android 开发：基础架构 现代化 Android 开发：数据类 现代化 Android 开发：逻辑层 现代化 Android 开发：组件化与模块化的抉择（本文） 现代化 Android 开发：多 Activity 多 Page 的 UI 架构 现代化 Android 开发：Jetpack Compose 最佳实践 现代化 Android 开发：性能监控 项目初始的时候，一般都是使用一个分层架构，接入各种框架，然后就写业务代码。但如果项目慢慢变大，那就会出现很多项目管理的问题，诸如： 代码复用与抽象问题 编译速度问题 版本迭代速度问题 所以组件化、模块化、动态化、插件化、跨平台等各种技术就会被提及被重视。 组件化 我们已经度过了洪荒时期的 Android 开发，因为官方已经给出了非常优秀的 Jetpack 组件库，所以我们目前更多的是制作业务型的组件与抽象，去解决某一类场景或者大家都可能用到而写起…

## 92. 关于 Android 无障碍手势探索，这里给出了一些新方向自 Android 11起，TalkBack 9.1及以上版本 - 掘金

- URL: https://juejin.cn/post/7265155568398090279
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-a11y`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; 关于 Android 无障碍手势探索，这里给出了一些新方向
- Excerpt: 关于 Android 无障碍手势探索，这里给出了一些新方向 深圳市信息无障碍研究会 2023-08-09 1,372 阅读8分钟 关注 小A提要 自 Android 11起，TalkBack 9.1及以上版本发生了一些比较明显变化，比如增加了新的多指手势逻辑，正式结束了 Android 持续了近10年的单指操作和双指滚动基础手势项，这是否传递了无障碍手势不够用的焦虑？ 作为无障碍手势的使用者和研究者，信息无障碍研究会专家委员会用户体验专家吴力权关注到这一现象，试图抛砖引玉地浅谈无障碍手势发展背后的意义，同时希望能够给大家带来一些启发。 当你在 PC 端为某个文件重命名时，是否会下意识先将鼠标放在目标文件上，然后右键单击，选择重命名选项？这对于全靠读屏的视障用户来说，并不是最高效的方式，毕竟你可以一目十行，而读屏用户却不得不一个个听取菜单项。同样的文件命名，读屏用户很可能更习惯于听到对应目标文件后，直接按下 F2 键进入编辑，而后回车。 而无障碍手势就像 PC 时代的热键一样，是捷径的象征，对于无障碍交互来说，它们拥有更加重要的作用和意义。在移动端，例如 Android 端开启 Talk…

## 93. 【Flutter】组件化除了使用melos还有其他方案吗？像Android一样自行实现组件化组件化一直是移动端比较流行的 - 掘金

- URL: https://juejin.cn/post/7362729128477212691
- Skill hints: `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-scaling-evolution`
- Headings: 首次登录 / 注册免费领取; 【Flutter】组件化除了使用melos还有其他方案吗？像Android一样自行实现组件化; 让 Flutter 像 Android 一样的的组件化; 前言; 一、组件化方案选型; 二、通用基类与项目服务类的抽离; 三、各模块与组件的定义; 四、组件化中资源的处理
- Excerpt: 【Flutter】组件化除了使用melos还有其他方案吗？像Android一样自行实现组件化 Newki 2024-04-28 3,986 阅读17分钟 专栏： Flutter 关注 让 Flutter 像 Android 一样的的组件化 前言 组件化一直是移动端比较流行的开发方式，有着编译运行快，业务逻辑分明，任务划分清晰等优点。虽然 Flutter 可以在开发中实时预览页面不需要经常的重新运行，相对而言看起来收益没有Android组件化那么高。 与 Flutter 的热重载相比，Android 项目的编译时间较长，尤其是在项目规模较大时，这可能会影响开发效率，但是组件化的的确确在其他方面也是可以提高代码的可维护性、复用性和团队的协作效率。特别是独立运行单独组件，也是可以提升一些效率的。 我之前讲过 Android 组件化【传送门】。我们 Android 的组件化往往基于模块化（Module）来实现。每个模块可以是一个功能独立的组件，比如用户模块、支付模块等，这些模块在项目中以依赖库的形式存在。而通过各种方式让此模块能独立运行从而达到组件化的效果。 相对应的 Flutter 项目的组…

## 94. Android完美判断是否开启无障碍服务功能 - 掘金

- URL: https://juejin.cn/post/6844903809135689742
- Skill hints: `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-a11y`
- Headings: 首次登录 / 注册免费领取; Android完美判断是否开启无障碍服务功能; 背景; 代码实现
- Excerpt: Android完美判断是否开启无障碍服务功能 云在天上飞啊 2019-03-28 5,046 阅读2分钟 关注 原文链接： www.jianshu.com 背景 标准Android系统提供AccessibilityService以满足残障人群使用App的需求，同时提供talkback服务以语音播报的方式提供服务，开发者也可能通过继承实现AccessibilityService实现自己的无障碍支持。目前市面上已经存在一些无障碍支持软件如保益悦听、点明安卓、解说等，这类软件同样是基于语音播报的方式提供服务。 此外，还有些软件如爱奇异App也使用了AccessibilityService，然而此类App不是为了提供无障碍服务，而是使用AccessibilityService以实现诸如自动安装等功能，所以在进行无障碍服务是否开启的判断中要排除此类App使用AccessibilityService的方式。 所以如何准确判断用户是否开启无障碍服务需要考虑以上所有场景。 代码实现 综上所述，具体实现代码如下： java 代码解读复制代码public static boolean isAccessib…

## 95. 论React-Native如何搭建以离线APP优先的项目公司的产品的因为地区，在某种情况下，无法连接网络。必须使用APP - 掘金

- URL: https://juejin.cn/post/6844903909224349710
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-error-ux`
- Headings: 首次登录 / 注册免费领取; 论React-Native如何搭建以离线APP优先的项目; 前言; 拥抱离线优先; 数据先修改后同步; Redux Offline; 统一数据格式, normalizr; 结语
- Excerpt: 论React-Native如何搭建以离线APP优先的项目 聪明的竹子爱学习 2019-08-09 1,554 阅读3分钟 关注 前言 长久以来，在开发移动端应用（包括 Web 应用，以下简称「应用」）时，我们习惯性地将「离线」当作一种错误来对待。作为应用的创建者，我们在越来越稳定和快速的办公网络下设计和开发着这些应用，渐渐地对那些做不到时刻在线的用户们失掉了同理心。实际上这些「掉了线」的用户离我们并不远，他们也许是通勤路上不得不挤进没有信号的地铁中的上班族，也许是喜欢拿着手机跑进 Wi-Fi 鞭长莫及的厕所蹲马桶的游戏玩家。他们在我们身边，他们就是我们。来自 《Redis 入门指南》作者 李子骅 luin 拥抱离线优先 公司的产品的因为地区，在某种情况下，无法连接网络。必须使用APP的某功能，保证一线业务人员的工作能正常运行。提供离线的功能，对我司的产品来说意义重大。 为了满足这些复杂而又琐碎的离线需求。我们最终确定了 离线优先 的开发模式。 离线不是一种错误，在线则是一种特性 离线优先指的是开发应用时以离线为目标场景，同时针对联网的情况增加额外的功能。就我司的产品而言，我们会预设用户…

## 96. Android离线数据同步：实用指南及优化策略本文介绍了Android离线数据同步的重要性、实现步骤和技术，以及后台网络 - 掘金

- URL: https://juejin.cn/post/7408008683366613043
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-remote-state`
- Headings: 首次登录 / 注册免费领取; Android离线数据同步：实用指南及优化策略; 一、Android离线数据同步的步骤; 二、冲突解决方案; 三、后台网络任务的优化策略; 四、实战案例分享; 五、总结
- Excerpt: Android离线数据同步：实用指南及优化策略 陆业聪 2024-08-29 1,508 阅读5分钟 专栏： 大前端修炼手册 关注 在构建 Android 应用时，离线数据同步是一个不可或缺的环节。无论是网络状况不佳，还是用户处于飞行模式，离线数据同步都能让用户在无网络的情况下继续使用应用，并在网络恢复时同步数据。本文将详细介绍如何在 Android 应用中实现离线数据同步，以及如何优化后台网络任务的性能和稳定性。 一、Android离线数据同步的步骤 在 Android 应用中实现离线数据同步，通常需要以下几个步骤： 数据存储：可以使用 SQLite 数据库、SharedPreferences 或者文件系统来存储用户的数据。例如，可以创建一个 SQLite 数据库来存储用户的笔记，或者使用 SharedPreferences 来存储用户的设置。 网络检测：可以使用 ConnectivityManager 类来检测设备的网络状况。当设备连接到网络时，可以开始同步数据。 数据同步：可以使用 HttpUrlConnection 或者 OkHttp 来将本地的数据同步到服务器，同时将服务器的…

## 97. 创建一个离线优先，数据驱动的渐进式 Web 应用程序在本文中，您将学习如何使用 Workbox 和 IndexedDB - 掘金

- URL: https://juejin.cn/post/6844903558228230158
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-remote-state`, `cn-mobile-networking`
- Headings: 首次登录 / 注册免费领取; 创建一个离线优先，数据驱动的渐进式 Web 应用程序; 概述; 将会学习到; 应该了解的; 需具备的条件; 设置; 安装依赖并启动服务
- Excerpt: 创建一个离线优先，数据驱动的渐进式 Web 应用程序 夜色镇歌 2018-02-01 1,161 阅读9分钟 关注 原文链接： blog.catwen.cn 原文地址：Build an offline-first, data-driven PWA译文出自：夜色镇歌的个人博客 概述 在本文中，您将学习如何使用 Workbox 和 IndexedDB 创建离线优先、数据驱动的渐进式Web应用程序（PWA）。在离线的情况下也可以使用后台同步功能将应用程序与服务器同步。 将会学习到 如何使用 Workbox 缓存应用程序 如何使用 IndexedDB 存储数据 如何在用户脱机时从 IndexedDB 中检索和显示数据 脱机时如何保存数据 如何在脱机时使用后台同步更新应用程序 应该了解的 HTML, CSS, 和 JavaScript ES2015 Promises 如何使用命令行 熟悉一下 Workbox 熟悉一下 Gulp 熟悉一下 IndexedDB 需具备的条件 拥有 terminal/shell 访问权限的电脑 Chrome 52 或更高版本 编辑器 Nodejs 和 npm 设置 如…

## 98. 创建一个离线优先的React Native应用有很多理由考虑构建一个离线优先的React Native应用。你甚至在构建 - 掘金

- URL: https://juejin.cn/post/7068162654736482341
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-design`
- Headings: 首次登录 / 注册免费领取; 创建一个离线优先的React Native应用; 什么是 "离线优先"？; 实施离线优先的方法; 使用react-native-offline和Redux实现本地优先的功能; 使用 redux-offline 启用离线优先的功能; 在复杂的、离线优先的React Native应用中使用WatermelonDB; 为数据密集型应用程序使用MongoDB Realm
- Excerpt: 创建一个离线优先的React Native应用 前端小工 2022-02-24 1,232 阅读9分钟 关注 有很多理由考虑构建一个离线优先的React Native应用。你甚至在构建你的应用之前就需要考虑这样做，因为如果你等到你的应用因为缓慢或没有反应而受到批评，可能就太晚了。 但离线优先并不是一个一刀切的解决方案。有几种方法可以实现离线优先，根据你的应用程序的结构，一些方法可以在不改变应用程序的架构的情况下发挥作用，而另一些则不行。在这篇文章中，我们将介绍在React Native中实现离线优先的五种方法。 什么是 "离线优先"？ 离线优先是指你构建你的React Native应用，使其能够在有或没有互联网连接的情况下工作。你可以通过各种方式做到这一点，但让我们看看为什么我们要利用离线优先的应用程序。 最明显的原因是，你的应用程序可能会在有间歇性或没有移动电话服务的地方被访问，这就是为什么我首先开始建立一个离线优先的应用程序。我的应用程序因为失去连接而收到负面评论。实施离线优先可以解决这个问题，但使用它还有另一个原因：在本地保存数据的速度更快。 无论你有什么类型的移动连接，都会有延…

## 99. 替代 Evernote！离线优先、数据安全的个人笔记 | 开源日报 No.205joplin 是一个安全的笔记和待办事项 - 掘金

- URL: https://juejin.cn/post/7348105395137019958
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-networking`, `cn-mobile-security`, `cn-mobile-observability`
- Headings: 首次登录 / 注册免费领取; 替代 Evernote！离线优先、数据安全的个人笔记 | 开源日报 No.205; laurent22/joplin; FuelLabs/fuels-rs; wasp-lang/open-saas; cvlab-columbia/zero123; NativePHP/laravel
- Excerpt: 替代 Evernote！离线优先、数据安全的个人笔记 | 开源日报 No.205 刘拾柒 2024-03-20 718 阅读2分钟 专栏： 开源日报 关注 laurent22/joplin Stars: 40.4k License: NOASSERTION joplin 是一个安全的笔记和待办事项应用程序，具有 Windows、macOS、Linux、Android 和 iOS 的同步功能。 可以处理大量笔记，可以组织成笔记本 笔记可搜索，并且支持标签和 Markdown 格式 支持从 Evernote 导入格式化内容和资源 采用“离线优先”策略，确保数据始终在手机或电脑上可访问 支持端到端加密进行安全同步 提供全平台快速搜索功能，并支持插件与主题定制 适用于多个操作系统，并提供 Web Clipper 插件 FuelLabs/fuels-rs Stars: 34.3k License: Apache-2.0 fuels-rs 是 Fuel Network 的 Rust SDK。 该项目主要功能、关键特性、核心优势包括： 启动 Fuel 节点 部署合约 与部署的合约进行交互 生成类型安…

## 100. Android无障碍自动化结合opencv实现支付宝能量自动收集Android无障碍服务可以操作元素，手势模拟，实现基本 - 掘金

- URL: https://juejin.cn/post/7383100103001636874
- Skill hints: `cn-mobile-a11y`
- Headings: 首次登录 / 注册免费领取; Android无障碍自动化结合opencv实现支付宝能量自动收集; opencv识别能量球; 思路; 实现; 点击能量球; 最终效果
- Excerpt: Android无障碍自动化结合opencv实现支付宝能量自动收集 lqven 2024-06-22 1,326 阅读4分钟 关注 Android无障碍服务可以操作元素，手势模拟，实现基本的控制。opencv可以进行图像识别。两者结合在一起即可实现支付宝能量自动收集。opencv用于识别能量，无障碍服务用于模拟手势，即点击能量。 当然这两者结合不单单只能实现这些，还能做很多自动化的程序，如芭芭农场自动施肥、蚂蚁庄园等等的自动化，甚至游戏的自动化也没问题。 下面简单介绍下核心的实现逻辑 核心步骤 准确识别多个能量球位置 准确点击能量球位置 opencv识别能量球 OpenCV是一个可用于开发实时的图像处理、计算机视觉以及模式识别可商用的开源库-opencv介绍 思路 使用opencv怎么识别能量球呢？ 使用opencv的模板匹配。即，将能量球单独裁剪出来作为模板，再将其与屏幕图像进行匹配，筛选匹配分值最高的结果即获取能量球在屏幕中的位置。 实现 1. 项目集成opencv-android版 arduino 代码解读复制代码dependencies { implementation 'org…

## 101. Service Worker缓存策略：离线优先与网络优先Service Worker 是一种运行在浏览器后台的脚本，可以 - 掘金

- URL: https://juejin.cn/post/7393740927170773055
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-remote-state`
- Headings: 首次登录 / 注册免费领取; Service Worker缓存策略：离线优先与网络优先; Service Worker 基础; 离线优先（Cache First）; 网络优先（Network First）; 综合策略：Stale-While-Revalidate（更新后使用）; 高级话题与最佳实践; 测试与调试
- Excerpt: Service Worker缓存策略：离线优先与网络优先 天涯学馆 2024-07-21 787 阅读4分钟 专栏： 大前端架构 关注 Service Worker 是一种运行在浏览器后台的脚本，可以拦截并处理网络请求，实现离线体验、缓存策略、推送通知等功能。在缓存策略中，“离线优先”与“网络优先”是两种常见的策略. Service Worker 基础 Service Worker 需要在用户的浏览器中注册，然后安装并在后台运行。其生命周期包括注册、安装、激活、接收请求等阶段。 javascript 代码解读复制代码if ('serviceWorker' in navigator) { window.addEventListener('load', function() { navigator.serviceWorker.register('/sw.js').then(function(registration) { console.log('Service Worker Registered:', registration); }).catch(function(error) { c…

## 102. 2024 Android 大厂面试-插件化、模块化、组件化、热修复、增量更新、GradleAndroid 类加载器 Pa - 掘金

- URL: https://juejin.cn/post/7412506389346664502
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-scaling-evolution`
- Headings: 首次登录 / 注册免费领取; 2024 Android 大厂面试-插件化、模块化、组件化、热修复、增量更新、Gradle
- Excerpt: 2024 Android 大厂面试-插件化、模块化、组件化、热修复、增量更新、Gradle 用户068374141344 2024-09-09 175 阅读11分钟 关注 Android 类加载器 PathClassLoader.java DexClassLoader.java BaseDexClassLoader.java DexPathList.java （1）PathClassLoader：只能加载已经安装到Android系统中的apk文件（/data/app目录），是Android默认使用的类加载器。 （2）DexClassLoader：可以加载任意目录下的dex/jar/apk/zip文件，比PathClassLoader更灵活，是实现热修复的重点。 // PathClassLoader public class PathClassLoader extends BaseDexClassLoader { public PathClassLoader(String dexPath, ClassLoader parent) { super(dexPath, null, null, …

## 103. [译] 设计离线优先的网络应用当我们构建网络应用时，总是会假设用户和我们所拥有的外部条件是一样的。我们认为他们也拥有最先 - 掘金

- URL: https://juejin.cn/post/6844904001813610503
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-error-ux`
- Headings: 首次登录 / 注册免费领取; [译] 设计离线优先的网络应用; 设计离线优先的网络应用; 问题盘点; 网络连接的生命周期; 棘手的网络连接场景; 本地数据的丢失; 像处理错误那样处理离线
- Excerpt: [译] 设计离线优先的网络应用 liuyuqi1989 2019-11-21 2,120 阅读16分钟 关注 原文地址：Designing Offline-First Web Apps 原文作者：Alex Feyerke 译文出自：掘金翻译计划 本文永久链接：github.com/xitu/gold-m… 译者：EmilyQiRabbit 校对者：Alfxjx，xionglong58 设计离线优先的网络应用 当我们构建网络应用时，总是会假设用户和我们所拥有的外部条件是一样的。我们认为他们也拥有最先进的设备、最新版的软件，以及最快的网络连接速度。虽然我们可能会一直使用一套用过时的设备和浏览器用于测试，但是却花很多时间在现代的、在线的台式机设备上进行开发。 对于我们来说，连接失败或者连接服务的速度很慢，都只是暂时性的问题，我们只用一个错误信息来处理即可。从这个角度来看，我们很容易认为，随着网络覆盖范围的扩大和服务速度的加快，连通性、移动端或其他方面的问题会随着时间的推移自行解决。而只要我们的用户位于地面上开阔的、信号良好并且不那么拥挤的城市里，这样确实是可行的。 但是一旦这些用户进入位于地…

## 104. Android 当无障碍遇到TextView富文本可能存在的一些锅引言 在日常开发中我们常常需要部分内容以链接的形式呈现 - 掘金

- URL: https://juejin.cn/post/7263858148276125751
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-observability`, `cn-mobile-a11y`
- Headings: 首次登录 / 注册免费领取; Android 当无障碍遇到TextView富文本可能存在的一些锅; 引言; 背景; 试验想法; 源码分析; AccessibilityNodeInfo.java; SpannableStringBuilder.java
- Excerpt: Android 当无障碍遇到TextView富文本可能存在的一些锅 YuongzZw 2023-08-06 2,393 阅读5分钟 关注 引言 在日常开发中我们常常需要部分内容以链接的形式呈现，以"隐私协议"和"用户许可协议"最为常见。如下图中的效果： 上面的样式可以利用TextView + SpannableString 来实现富文本的样式，不过这里主题不是它，在这里不再多做赘述，感兴趣的小伙伴可以自行去搜索TextView如何实现富文本的方案即可。 背景 在项目的APM后台里，有一个富文本相关的崩溃有2800+的频率，如下所示： 进入详情查看崩溃堆栈又找不到任何项目相关代码的堆栈，只有Android源码的堆栈，这让排查问题难度大大增加。 详细堆栈： java 代码解读复制代码FATAL EXCEPTION: main java.lang.IndexOutOfBoundsException: setSpan (-1 ... -1) starts before 0 at android.text.SpannableStringBuilder.checkRange(SpannableSt…

## 105. 面试中如何回答关于组件化的问题？在Android面试中，关于组件化的面试题通常涉及到组件化的概念、实现、优势、挑战以及最 - 掘金

- URL: https://juejin.cn/post/7417847512419713035
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-networking`
- Headings: 首次登录 / 注册免费领取; 面试中如何回答关于组件化的问题？; 1. 什么是组件化，为什么需要组件化？; 2. 在Android中如何实现组件化？; 3. 组件化有哪些优势？; 4. 组件化面临的挑战是什么？; 5. 如何管理组件间的依赖关系？; 6. 组件化中的模块是如何独立运行的？
- Excerpt: 面试中如何回答关于组件化的问题？ AntDream 2024-09-24 340 阅读5分钟 专栏： Android面试锦集 关注 本文首发于公众号“AntDream”，欢迎微信搜索“AntDream”或扫描文章底部二维码关注，和我一起每天进步一点点 在Android面试中，关于组件化的面试题通常涉及到组件化的概念、实现、优势、挑战以及最佳实践。以下是一些常见的面试题以及对应的回答： 1. 什么是组件化，为什么需要组件化？ 回答： 组件化是一种软件架构方法，它将应用程序分解为独立的、可复用的组件或模块。每个组件封装了特定的功能，并且可以独立开发、测试和部署。组件化可以提高代码的可维护性、可测试性和可重用性。它还允许多个团队并行工作，减少代码冲突，并加快开发速度。 2. 在Android中如何实现组件化？ 回答： 在Android中实现组件化通常涉及以下步骤： 将应用拆分为多个模块，每个模块代表一个功能域。 使用Gradle的multi-project构建系统来管理这些模块。 通过接口定义模块间的通信，可以使用AIDL或依赖注入框架（如Dagger）。 使用路由框架（如ARouter）来…

## 106. Android进程永生技术终极揭秘：进程被杀底层原理、APP应对技巧 - 知乎

- URL: https://zhuanlan.zhihu.com/p/109352950
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-remote-state`
- Headings: Android进程永生技术终极揭秘：进程被杀底层原理、APP应对技巧; 1、引言; 2、本文作者; 3、混乱的进程保活，一个黑暗的时代; 4、限制进程保活，大势所趋; 5、进程永生技术，后Andriod保活时代的产物; 6、Android保活的底层技术原理; 7、APP对抗被杀的实现思路
- Excerpt: ​直答82消息99+私信创作中心Android进程永生技术终极揭秘：进程被杀底层原理、APP应对技巧首发于即时通讯技术Android进程永生技术终极揭秘：进程被杀底层原理、APP应对技巧Jack Jiang​​互联网行业 法定代表人​关注她收录于 · 即时通讯技术35 人赞同了该文章1、引言上个月在知乎上发表的由“袁辉辉”分享的关于TIM进程永生方面的文章（即时通讯网重新整理后的标题是：《史上最强Android保活思路：深入剖析腾讯TIM的进程永生技术》），短时间内受到大量关注，可惜在短短的几十个小时后，就在一股神秘力量的干预下被强行删除了。。。▲ 该文在知乎上从发布到删除的时间历程（中间省略了N条读者的评论）在《史上最强Android保活思路：深入剖析腾讯TIM的进程永生技术》一文重新整理发布后的数小时内，作者田维术（博客名：Weishu）快速响应，针对TIM进程永生这个话题，对Android进程永生技术进行了终极揭密，从Android系统源码层面，通俗易懂地讲解了Andorid进程被杀的底层原理（也即是本文将要分享的内容），并详细探讨APP如何对抗系统被杀的技巧实践（并同时提供了参…

## 107. 移动应用无障碍1：信息无障碍概念和现状 - 知乎

- URL: https://zhuanlan.zhihu.com/p/659366536
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-a11y`
- Headings: 移动应用无障碍1：信息无障碍概念和现状; 01 概念; 信息无障碍; 数字鸿沟; 02 障碍群体; 重点受益群体; 需求分类及解决方法; 03 国内现状
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍1：信息无障碍概念和现状首发于移动应用无障碍移动应用无障碍1：信息无障碍概念和现状tracyw00上善若水，覆舟载艇 | 公众号思考士多​关注她收录于 · 移动应用无障碍2 人赞同了该文章​目录收起01 概念02 障碍群体03 国内现状04 无障碍标准规范我今年买了个无障碍课程，讲如何在移动端实现信息无障碍，最近学完了。下面这些是我的学习笔记，如涉及侵权请联系删除 我也弄了思维导图，公众号后台回复【移动无障碍笔记】获取01 概念信息无障碍信息无障碍是指通过信息化手段弥补身体机能、所处环境等存在的差异，使任何人(无论是健全人还是残疾人、无论是年轻人还是老年人）都能平等、方便、安全地获取、交互、使用信息。从技术角度，信息无障碍具体指的是：①信息领域自身技术、硬件设备/设施、软件服务的无障碍化；②信息领域与建筑、交通等其他领域无障碍环境建设的融合。信息无障碍的价值所在：提升产品体验：为无障碍设计的功能通常会让所有用户都受益。潜在用户市场：无障碍的产品可以让每个人使用;障碍用户也有强大的市场流量。响应政策趋势：国内正抓紧完善无障碍政策法规，无障碍是…

## 108. 移动应用无障碍2：移动应用无障碍规范 - 知乎

- URL: https://zhuanlan.zhihu.com/p/659414194
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-a11y`, `cn-mobile-error-ux`
- Headings: 移动应用无障碍2：移动应用无障碍规范; 01 可感知性; 02 可操作性; 03 可理解性; 04 兼容性; 推荐阅读; 从SIM到eSIM，从运营商和订阅用户的视角观察移动网络技术的进步; 云接入: 中移动的涅槃
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍2：移动应用无障碍规范首发于移动应用无障碍移动应用无障碍2：移动应用无障碍规范tracyw00上善若水，覆舟载艇 | 公众号思考士多​关注她收录于 · 移动应用无障碍2 人赞同了该文章​目录收起01 可感知性02 可操作性03 可理解性04 兼容性我今年买了个无障碍课程，讲如何在移动端实现信息无障碍，最近学完了。下面这些是我的学习笔记，如涉及侵权请联系删除 我也弄了思维导图，公众号后台回复【移动无障碍笔记】获取以下规范出自2022年3月发布实施的《T/TAF 113-2022移动应用内容可访问性信息无障碍技术服务评测规范指引》。技术要求有4大原则：可感知性、可操作性、可理解性和兼容性，其中可再细分为16项准则和16小项技术要求。01 可感知性非文本处理验证码如果移动应用中存在非文本验证码，则应提供可被不同类型器官（视觉听觉触觉等）接受的替代表现形式，以适应不同的残疾人使用。测试方法：a)找出非文本验证码；b)测试非文本验证码是否具有适合多种残疾人使用的不同的操作形式。非文本链接如果移动应用内容中存在非文本链接（如图片），应为非文本链接提供替…

## 109. 移动应用无障碍3：常见的无障碍辅助技术 - 知乎

- URL: https://zhuanlan.zhihu.com/p/659417955
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-security`, `cn-mobile-a11y`, `cn-mobile-feature-flags`
- Headings: 移动应用无障碍3：常见的无障碍辅助技术; 01 iOS辅助功能; 视力; 听力; 认知能力; 02 Android辅助功能; 视觉; 听觉
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍3：常见的无障碍辅助技术首发于移动应用无障碍移动应用无障碍3：常见的无障碍辅助技术tracyw00上善若水，覆舟载艇 | 公众号思考士多​关注她收录于 · 移动应用无障碍2 人赞同了该文章​目录收起01 iOS辅助功能视力听力认知能力02 Android辅助功能视觉听觉移动03 常见的辅助功能04 辅助功能的运行原理我今年买了个无障碍课程，讲如何在移动端实现信息无障碍，最近学完了。下面这些是我的学习笔记，如涉及侵权请联系删除 我也弄了思维导图，公众号后台回复【移动无障碍笔记】获取​辅助功能是指一类软硬件设备，它提供的特殊或增强功能，能够满足障碍用户的需求。iOS系统和Android系统的辅助功能分类略有不同，以下分开介绍。01 iOS辅助功能视力旁白功能朗读内容放大器文字大小显示设置缩放口述影像听力对话增强助听设备耳机调节声音识别FaceTime通话实时收听知觉提醒肢体活动能力语音控制切换控制辅助触控备选输入轻点背面Siri触控调节认知能力背景音朗读内容Safari浏览器的阅读器引导式访问面容识别iCloud钥匙串听写更多详情可以在苹果设备…

## 110. 移动应用无障碍4：移动端读屏操作&常见的读屏无障碍问题 - 知乎

- URL: https://zhuanlan.zhihu.com/p/659418980
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-a11y`
- Headings: 移动应用无障碍4：移动端读屏操作&常见的读屏无障碍问题; 01 移动端读屏操作; 02 常见的读屏无障碍问题; 03 读屏交互预期; 推荐阅读; 从零开始用QT编写一个Android投屏、PC反控软件(一)--ADB基础知识; 华为智慧屏摆脱机顶盒和遥控器，动动嘴就能看免费高清稳定的运营商源的IPTV电视直播; 什么，只需三步即可将iphone投屏到Mac上
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍4：移动端读屏操作&常见的读屏无障碍问题首发于移动应用无障碍移动应用无障碍4：移动端读屏操作&常见的读屏无障碍问题tracyw00上善若水，覆舟载艇 | 公众号思考士多​关注她收录于 · 移动应用无障碍2 人赞同了该文章​目录收起01 移动端读屏操作02 常见的读屏无障碍问题03 读屏交互预期我今年买了个无障碍课程，讲如何在移动端实现信息无障碍，最近学完了。下面这些是我的学习笔记，如涉及侵权请联系删除 我也弄了思维导图，公众号后台回复【移动无障碍笔记】获取01 移动端读屏操作移动端常用读屏软件iOS系统：旁白Android系统：系统默认TalkBack，部分手机厂商未在系统中保留，可自行下载。也可选择第三方软件，如保益悦听、解说、天坦、点明等。鸿蒙系统：系统默认屏幕朗读，华为部分机型默认搭载TalkBack。旁白基础操作打开/关闭：在设置-辅助功能，或者喊Siri打开，或者连按三下侧边按钮或Home键手势：TalkBack基础操作打开/关闭：在设置-无障碍，或者用语音助手，或者同时按住两个音量键长按3秒。各个手机厂商OEM系统路径略有不同。…

## 111. 移动应用无障碍5：产品无障碍设计 - 知乎

- URL: https://zhuanlan.zhihu.com/p/659419627
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-a11y`, `cn-mobile-error-ux`
- Headings: 移动应用无障碍5：产品无障碍设计; 01 理念; 02 要点; 03 常见误区; 推荐阅读; 没有用户数据时如何搭建推荐系统？用这三种办法！; WSDM 2022 | 跨领域推荐中的个性化迁移用户兴趣偏好; 可解释推荐系统：身怀绝技，一招击中用户心理
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍5：产品无障碍设计首发于移动应用无障碍移动应用无障碍5：产品无障碍设计tracyw00上善若水，覆舟载艇 | 公众号思考士多​关注她收录于 · 移动应用无障碍2 人赞同了该文章我今年买了个无障碍课程，讲如何在移动端实现信息无障碍，最近学完了。下面这些是我的学习笔记，如涉及侵权请联系删除 我也弄了思维导图，公众号后台回复【移动无障碍笔记】获取01 理念无障碍设计是从障碍群体的实际出发，针对障碍群体需求或类似体验场景做出的产品设计，以满足特殊需求首要任务。无障碍设计和其他产品功能/特性的设计流程是一样的。做无障碍设计往往会考虑包容性和通用性。通用设计旨在让产品、服务和环境更容易为每个人所用。通用设计考虑了用户的能力差异，使产品、服务和环境对不同用户的使用体验具有结果上的一致性，往往代表同一个设计可以被所有人使用。包容性设计强调以人为中心，用户的能力和需求是设计的根本决定因素。并不意味着为所有人设计同样的一件产品，而是为不同人不同场景设计参与方式，让每个人都有归属感。02 要点可感知的信息和用户界面可操作的用户界面和导航可理解的信息和用户界面兼容…

## 112. 移动应用无障碍6：iOS无障碍组建、属性与实践 - 知乎

- URL: https://zhuanlan.zhihu.com/p/659642824
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-a11y`
- Headings: 移动应用无障碍6：iOS无障碍组建、属性与实践; 01 焦点; 02 朗读; 03 手势操作; 04 转子; 05 页面设计; 推荐阅读; 如何用 iPhone 控制 Apple TV
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍6：iOS无障碍组建、属性与实践首发于移动应用无障碍移动应用无障碍6：iOS无障碍组建、属性与实践tracyw00上善若水，覆舟载艇 | 公众号思考士多​关注她收录于 · 移动应用无障碍2 人赞同了该文章我今年买了个无障碍课程，讲如何在移动端实现信息无障碍，最近学完了。下面这些是我的学习笔记，如涉及侵权请联系删除 我也弄了思维导图，公众号后台回复【移动无障碍笔记】获取在无障碍上，苹果是我和众多视障朋友最喜欢的厂商了，是它引领了智能手机的配置无障碍功能，每年的残障相关节日也有足够的人文关怀。由于出色的旁白功能，我认识的大部分视障者都在用苹果手机。iOS具备的无障碍功能已经在第三篇讲了，这里讲技术实践。其他网站如CSDN、阿里云社区也有移动端开发的帖子，技术方案更加详细，进一步学习的可以去找它们。01 焦点焦点是开启旁白功能后，点击屏幕聚焦后会出现黑色的边框。旁白会播报焦点内的元素信息。焦点通过isAccessibilityElement属性控制，设置为NO时元素不可被聚焦。02 朗读朗读相关属性accessibilityLabel标签，一个简…

## 113. 移动应用无障碍7：Android无障碍组建、属性与实践 - 知乎

- URL: https://zhuanlan.zhihu.com/p/659644930
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-client-state`
- Headings: 移动应用无障碍7：Android无障碍组建、属性与实践; 01 标记界面元素; 02 焦点导航; 03 设置元素类型和状态; 04 无障碍对象; 05 无障碍API; 推荐阅读; 继续收紧，Android 17禁止App检测开发者模式
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍7：Android无障碍组建、属性与实践首发于移动应用无障碍移动应用无障碍7：Android无障碍组建、属性与实践tracyw00上善若水，覆舟载艇 | 公众号思考士多​关注她收录于 · 移动应用无障碍2 人赞同了该文章我今年买了个无障碍课程，讲如何在移动端实现信息无障碍，最近学完了。下面这些是我的学习笔记，如涉及侵权请联系删除 我也弄了思维导图，公众号后台回复【移动无障碍笔记】获取作为掌握另一个主流操作系统Android的另一个大厂，谷歌也有无障碍方面的套件，并在开发平台Android Studio配置相关检查项。安卓开发官网有无障碍应用的设计、开发、测试等指导，可以访问https://developer.android.com/guide/topics/ui/accessibility?hl=zh-cn。说到谷歌，大三的时候，谷歌无障碍设计师夏冰莹姐姐让我开始考虑做信息无障碍的职业。可惜我在秋招和春招都找不到太多无障碍的岗位，可能国内公司都融入到普通岗位，没必要专门有一个吧，我只能放弃我四年的积累，转头去G端做产品了。01 标记界面元素…

## 114. 移动应用无障碍8：无障碍测试 - 知乎

- URL: https://zhuanlan.zhihu.com/p/660601577
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-a11y`
- Headings: 移动应用无障碍8：无障碍测试; 01 人工测试; 02 工具测试; 推荐阅读; GPT-5 为广告变现与“超级应用”奠定舞台; 使用S7-1200和1500 轻松连接物联网MQTT 消息服务器; 物联网 MQTT 服务质量级别; 语音识别的未来已来：深入了解faster-whisper的突破性进展
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍8：无障碍测试首发于移动应用无障碍移动应用无障碍8：无障碍测试tracyw00上善若水，覆舟载艇 | 公众号思考士多​关注她收录于 · 移动应用无障碍4 人赞同了该文章我今年买了个无障碍课程，讲如何在移动端实现信息无障碍，最近学完了。下面这些是我的学习笔记，如涉及侵权请联系删除 我也弄了思维导图，公众号后台回复【移动无障碍笔记】获取01 人工测试无障碍测试相关技能测试方法无障碍测试方法和执行步骤无障碍的缺陷类型和判定方法屏幕阅读器操作PC：NVDA, JAWS，争渡等macOS/iOS：旁白Android：Talkback障碍用户使用习惯障碍用户浏览方式的理解和学习障碍用户操作方式的理解和学习相关标准规范了解无障碍测试，无障碍实现相关的标准和规范无障碍测试方法元素的检测焦点的检测,是否应该存在焦点,焦点的尺寸是否合适标签朗读检测,内容是否恰当类型和状态朗读检测,内容是否正确,实现方式是否恰当操作检测,是否可以被执行,执行的方式是否合适操作反馈,执行后的结果是否可被获知,方式是否合理页面的检测焦点的拆分是否合理焦点扫动浏览顺序是否合理（一般从…

## 115. 记一次无障碍测试引发app崩溃问题的排查与解决在APP发版前，我们一般都会先跑mtc的自动化测试框架，也就是让脚本模拟用 - 掘金

- URL: https://juejin.cn/post/7469809220646010916
- Skill hints: `cn-mobile-observability`, `cn-mobile-a11y`
- Headings: 首次登录 / 注册免费领取; 记一次无障碍测试引发app崩溃问题的排查与解决; 1. 背景; 异常信息; 堆栈分析; 初步方案; 2.排查历程; 排查
- Excerpt: 记一次无障碍测试引发app崩溃问题的排查与解决 货拉拉技术 2025-02-11 2,657 阅读8分钟 关注 1. 背景 在APP发版前，我们一般都会先跑mtc的自动化测试框架，也就是让脚本模拟用户点击，跑通流程。这种方式能够显著提高测试效率，降低人力成本，同时也能提前发现潜在的问题，降低发版后的风险。然而，有一个crash频繁出现且没有规律，刚开始因为线上没有该case所以没关注，但随着crash次数变多，测试脚本跑不下去，阻塞了流程，这才引起了我们的的关注。 异常信息 该crash异常信息如下： 频率较高，导致测试脚本跑不下去，日志如下： php 代码解读复制代码 crash: Version: Long Msg: java.lang.IndexOutOfBoundsException: setSpan (-1 ... -1) starts before 0 at android.text.SpannableStringBuilder.checkRange(SpannableStringBuilder.java:1330) at android.text.SpannableStr…

## 116. 实现一套灰度发布系统需要考虑哪些问题？ - 知乎

- URL: https://www.zhihu.com/question/20584476/answer/2092873177919656782
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-observability`, `cn-mobile-feature-flags`
- Headings: 实现一套灰度发布系统需要考虑哪些问题？; 实现一套灰度发布系统需要考虑哪些问题？
- Excerpt: ​直答82消息99+私信创作中心实现一套灰度发布系统需要考虑哪些问题？关注问题​写回答系统架构高可用容错性灰度发布实现一套灰度发布系统需要考虑哪些问题？请也聊聊app灰度发布或灰度测试，升级版本或切换api等情况，如何保证用户体验无缝或无“感知”关注者776被浏览190,083关注问题​写回答​邀请回答​好问题 3​添加评论​分享​查看全部 24 个回答大大大大大芳​​PMP 项目管理专业人士资格证持证人​ 关注先选一条完整的业务链路，把“放一部分用户进来，发现问题，再退回去”跑通。然后再把这些动作做成平台。拿一个例子：电商 App 要升级优惠功能，涉及客户端、网关、订单服务、优惠服务，以及订单表里的优惠明细。做这套灰度系统，我会沿着一笔订单往下检查。1. 这个用户为什么会进新版？下一次还会不会进去？先确定分组单位。面向个人的功能可以按账号；企业应用可能要按租户，避免同一公司的同事看到两套互不兼容的流程。可以用稳定的账号标识加本次发布标识做分桶，逐步扩大覆盖范围。规则调整时，要能查到这个用户命中了哪条规则、哪个规则版本。如果每次请求重新抽签，用户看商品时一种优惠，结算时另一种优惠，就很…

## 117. Android 的后台进程为什么常被系统自动清理？ - 知乎

- URL: https://www.zhihu.com/question/2099457978105586625/answer/2102735563623249852
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-client-state`
- Headings: Android 的后台进程为什么常被系统自动清理？; Android 的后台进程为什么常被系统自动清理？; 最j8大的问题
- Excerpt: ​直答82消息99+私信创作中心Android 的后台进程为什么常被系统自动清理？关注问题​写回答操作系统Android 开发Android进程管理Android 后台Android 的后台进程为什么常被系统自动清理？关注者7被浏览1,963关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 4 个回答绅士喵​Linux话题下的优秀答主​ 关注21 人赞同了该回答两个原因，一个是刻意设计的技术原因，一个是环境放大了这个现象。首先，主流的移动端系统本就是严格限制后台任务的。其中很多人以为的苹果“不怎么”杀后台，实际上苹果比 Android 的限制要严得多得多。苹果的优化做得更好，还会使用障眼法。有时候恢复看上去是无缝的，容易造成一种假象它没有杀后台。其实手机设备待机能力在电子产品中算不错了，很多人可能基于自己的感受不认同。但你那是没有跟类似设备去对比。手机能进入一种深度休眠的模式（在 Android 中叫 Doze 模式）。如果没有这个机制，让它像电脑系统那样工作，基本上撑不到一个白天（哪怕你不怎么用）。你还觉得待机不强吗。深度休眠需要系统进入绝对空闲状态，应用必须停止活动。所…

## 118. 互联网公司为什么常用灰度发布而不直接全量上线？ - 知乎

- URL: https://www.zhihu.com/question/2109984273247776956/answer/2110425261984453238
- Skill hints: `cn-mobile-feature-flags`, `cn-mobile-design`
- Headings: 互联网公司为什么常用灰度发布而不直接全量上线？; 互联网公司为什么常用灰度发布而不直接全量上线？
- Excerpt: ​直答82消息99+私信创作中心互联网公司为什么常用灰度发布而不直接全量上线？关注问题​写回答软件开发软件测试系统架构互联网公司灰度发布互联网公司为什么常用灰度发布而不直接全量上线？关注者1被浏览98关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 1 个回答chadui123​ 关注1 人赞同了该回答一个原因是它们总是先上线一个初级版本跑马圈地试试反馈，再回头开始组织码农铺开开发、看到初级客户才开始做多次改进，有时候几年才能达到用户比较满意的服务呢。发布于2026-11-29 17:29・荷兰​赞同 1​​添加评论​收藏​喜欢​分享​​收起​零基础如何学习abaqus？以下回答来自仿真秀平台原创文章《初学者如何打开ABAQUS力学有限元仿真的大门》，经验非常值得借鉴。另仿真高研院推出「Abaqus结构仿真双证班」，更适合零基础小白从头学习并精通Abaqus，免...仿真秀App100+热议查看全部 1 个回答关于作者chadui123回答12,339文章0关注者1,851​关注他​发私信相关问题实现一套灰度发布系统需要考虑哪些问题？ 24 个回答大家都在搜换一换2026珠…

## 119. 互联网公司为什么常用灰度发布，而不直接全量上线？ - 知乎

- URL: https://www.zhihu.com/question/2112521058586775835/answer/2112894835321585989
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-feature-flags`, `cn-mobile-error-ux`, `cn-mobile-design`
- Headings: 互联网公司为什么常用灰度发布，而不直接全量上线？; 互联网公司为什么常用灰度发布，而不直接全量上线？
- Excerpt: ​直答82消息99+私信创作中心互联网公司为什么常用灰度发布，而不直接全量上线？关注问题​写回答架构软件工程互联网公司灰度发布产品上线互联网公司为什么常用灰度发布，而不直接全量上线？关注者1被浏览12关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 1 个回答知行笔记浮世万千吾爱有三 （24小时内礼貌性会回） 分享日常工作学习中碰到的一些好玩的东西。个人博客：https://www.richarvin.com​ 关注灰度发布，说白了就是新版本不一下子推给所有人。先让一小部分用户用新版本，盯一阵子，确认没毛病，再一点点扩大范围，直到所有人都用上。就像饭店上了一道新菜，不直接写进菜单推给全场，先让几桌客人尝尝，客人说好吃，再全面上。全量上线最大的毛病是，出问题就是所有人一起遭殃。假如新版本有个 bug，登录按钮点不了，全量上线就是所有用户都登不进来，客服电话立刻被打爆。灰度 1% 的话，只有 1% 的人碰到，剩下的 99% 还在老版本上正常用，团队有时间慢慢修。影响面小，修 bug 的压力也小得多。还有一个原因，测试环境测不出所有毛病。测试环境里的数据是造出来的，用户行为也是模…

## 120. 移动应用怎么做灰度？ - 知乎

- URL: https://www.zhihu.com/question/21714205/answer/19079888
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-observability`, `cn-mobile-feature-flags`
- Headings: 移动应用怎么做灰度？; 移动应用怎么做灰度？
- Excerpt: ​直答82消息99+私信创作中心移动应用怎么做灰度？关注问题​写回答移动应用软件工程应用程序（软件）软件测试Android移动应用怎么做灰度？我们期望覆盖足够多的机型和用户样本数，尽早发现崩溃等严重的问题。避免在市场发布后，用户出现大面积严重问题，紧急发布补丁版的情况。 各位自己的项目上有什…显示全部 ​关注者631被浏览58,667关注问题​写回答​邀请回答​好问题​1 条评论​分享​查看全部 14 个回答曾毅一直靠才华混饭吃，希望发展为靠外貌。 从事互联网行业​ 关注7 人赞同了该回答Android上比较容易灰度发布的。一、发布版本号较低的灰度测试版本，如beta版本号为3.1.0.1，正式发布时为3.1.1.0。发送的形式主要有：1、在单独的下载点/下载渠道发布灰度测试版本，比如在网页上开一个测试版下载的口子。2、通过APP内置的更新通知进行一定比例的发布，推送更新的机制在服务端需要处理好，比如APP启动时获取机器特征上传到服务器，然后对应下发版本更新通知，或者直接按百分比下发。这种实现较为复杂但可参考意义最大，一些PC软件也采用这种方法，比如我知道360、tencent。二、正…

## 121. 移动应用怎么做灰度？ - 知乎

- URL: https://www.zhihu.com/question/21714205/answer/3330126666
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-security`, `cn-mobile-observability`, `cn-mobile-feature-flags`
- Headings: 移动应用怎么做灰度？; 移动应用怎么做灰度？; 什么是App灰度发布？; 小程序生态繁盛，可以在App中内嵌小程序，实现灰度发布的能力吗？; App中运行小程序实现灰度发布有什么优势吗？; 灰度发布能力给移动应用业务带来哪些价值？
- Excerpt: ​直答82消息99+私信创作中心移动应用怎么做灰度？关注问题​写回答移动应用软件工程应用程序（软件）软件测试Android移动应用怎么做灰度？我们期望覆盖足够多的机型和用户样本数，尽早发现崩溃等严重的问题。避免在市场发布后，用户出现大面积严重问题，紧急发布补丁版的情况。 各位自己的项目上有什…显示全部 ​关注者631被浏览58,667关注问题​写回答​邀请回答​好问题​1 条评论​分享​查看全部 14 个回答FinFish​深圳凡泰极客科技有限责任公司 员工​ 关注在当今移动应用市场竞争激烈的环境下，如何更快地发布新版本、更精确地测试和调整、更好地了解用户需求和行为，成为了每个App开发者面临的重要挑战。在这个背景下，灰度发布和小程序容器技术成为了越来越受欢迎的解决方案。灰度发布是指将新版本应用程序推送给一部分用户进行测试和反馈的过程，而小程序容器技术则是将小程序运行在应用程序内部的技术，可以更快速、更安全、更好地发布和优化小程序。在本文中，我们将探讨在App开发中如何实现灰度发布，以及如何利用小程序容器技术进行更加快速、安全、优化的小程序发布，从而提高用户体验和满意度，促进用户留存和…

## 122. App新功能如何灰度发布？ - 知乎

- URL: https://www.zhihu.com/question/292468567/answer/3330024490
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-security`, `cn-mobile-observability`, `cn-mobile-feature-flags`
- Headings: App新功能如何灰度发布？; App新功能如何灰度发布？; 什么是App灰度发布？; 小程序生态繁盛，可以在App中内嵌小程序，实现灰度发布的能力吗？; App中运行小程序实现灰度发布有什么优势吗？; 灰度发布能力给移动应用业务带来哪些价值？
- Excerpt: ​直答82消息99+私信创作中心App新功能如何灰度发布？关注问题​写回答产品经理产品App新功能如何灰度发布？跟各位大大请教一波，主要关于Android和IOS平台中，对新增功能进行灰度发布，就是某些新功能只在部分用户端发布试验 这个灰度发布，主要问题有: 1…显示全部 ​关注者5被浏览1,248关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 1 个回答FinFish​深圳凡泰极客科技有限责任公司 员工​ 关注在当今移动应用市场竞争激烈的环境下，如何更快地发布新版本、更精确地测试和调整、更好地了解用户需求和行为，成为了每个App开发者面临的重要挑战。在这个背景下，灰度发布和小程序容器技术成为了越来越受欢迎的解决方案。灰度发布是指将新版本应用程序推送给一部分用户进行测试和反馈的过程，而小程序容器技术则是将小程序运行在应用程序内部的技术，可以更快速、更安全、更好地发布和优化小程序。在本文中，我们将探讨在App开发中如何实现灰度发布，以及如何利用小程序容器技术进行更加快速、安全、优化的小程序发布，从而提高用户体验和满意度，促进用户留存和增长。什么是App灰度发布？App灰度发…

## 123. 为什么有些AB测试要灰度发布？ - 知乎

- URL: https://www.zhihu.com/question/433008798/answer/3330132612
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-security`, `cn-mobile-observability`, `cn-mobile-feature-flags`
- Headings: 为什么有些AB测试要灰度发布？; 为什么有些AB测试要灰度发布？; 什么是App灰度发布？; 小程序生态繁盛，可以在App中内嵌小程序，实现灰度发布的能力吗？; App中运行小程序实现灰度发布有什么优势吗？; 灰度发布能力给移动应用业务带来哪些价值？
- Excerpt: ​直答82消息99+私信创作中心为什么有些AB测试要灰度发布？关注问题​写回答A/B 测试软件测试管理软件测试工程师为什么有些AB测试要灰度发布？关注者5被浏览2,617关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 4 个回答FinFish​深圳凡泰极客科技有限责任公司 员工​ 关注在当今移动应用市场竞争激烈的环境下，如何更快地发布新版本、更精确地测试和调整、更好地了解用户需求和行为，成为了每个App开发者面临的重要挑战。在这个背景下，灰度发布和小程序容器技术成为了越来越受欢迎的解决方案。灰度发布是指将新版本应用程序推送给一部分用户进行测试和反馈的过程，而小程序容器技术则是将小程序运行在应用程序内部的技术，可以更快速、更安全、更好地发布和优化小程序。在本文中，我们将探讨在App开发中如何实现灰度发布，以及如何利用小程序容器技术进行更加快速、安全、优化的小程序发布，从而提高用户体验和满意度，促进用户留存和增长。什么是App灰度发布？App灰度发布是指在应用程序发布的过程中，只向部分用户推送新版本的应用程序，而不是向所有用户推送。这样做的目的是为了在推出新版本之前进行测试和…

## 124. 移动系统或应用开发过程中，无障碍功能如何设计最为高效？ - 知乎

- URL: https://www.zhihu.com/question/435114060/answer/2333213404
- Skill hints: `cn-mobile-navigation`, `cn-mobile-security`, `cn-mobile-a11y`, `cn-mobile-error-ux`, `cn-mobile-design`
- Headings: 移动系统或应用开发过程中，无障碍功能如何设计最为高效？; 移动系统或应用开发过程中，无障碍功能如何设计最为高效？; ### 前言; 标准; 工具; 安卓端的实践; 参考资料
- Excerpt: ​直答82消息99+私信创作中心移动系统或应用开发过程中，无障碍功能如何设计最为高效？关注问题​写回答移动互联网iOS 开发Android 开发应用开发无障碍移动系统或应用开发过程中，无障碍功能如何设计最为高效？圆桌收录科技如何消除障碍无障碍设计需要和系统或应用底层一起设计，还是待功能完善后添加无障碍功能，各有何优劣？ 当代普通人生活离不开手机、电脑等数码产品。而屏幕之外，中国有近亿…显示全部 ​关注者3被浏览2,529关注问题​写回答​邀请回答​好问题​添加评论​分享​查看全部 4 个回答张赐荣​视障者、资深无障碍体验设计师、信息无障碍解决方案研发专家 张赐荣，视障者，信息无障碍解决方案研发专家。多年来，深耕于Web/PC/移动端可及性研究与实践工作，对跨平台无障碍解决方案拥有深刻的独特理论和丰富的实战经验。精通视障用户体验交互设计，致力于用技术解决无障碍问题。始终坚信“科技让生活更美好”。 个人网站： www.prc.cx ​ 关注移动端应用无障碍开发建议指南1. 可感知性1.1 验证码如果移动应用中存在非文本验证码（如拼图类、选图类验证方式）等老年人不易理解的验证方式，则应提供可…

## 125. 【发布策略】一篇文章让你分清金丝雀发布vs灰度发布 - 知乎

- URL: https://zhuanlan.zhihu.com/p/1901279348272661726
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-observability`, `cn-mobile-feature-flags`, `cn-mobile-error-ux`, `cn-mobile-design`
- Headings: 【发布策略】一篇文章让你分清金丝雀发布vs灰度发布; 1. 定义与核心逻辑; 2. 实现方式; 3. 适用场景; 4. 举个例子吧; 5.如何选择; 推荐阅读; 金丝雀(灰度)发版系列一，基于Kong实现
- Excerpt: ​直答82消息99+私信创作中心【发布策略】一篇文章让你分清金丝雀发布vs灰度发布首发于JUC-Java并发编程从挖坑到入土全解【发布策略】一篇文章让你分清金丝雀发布vs灰度发布秦她的菜野生程序员 / GISer + 重度懒癌咖啡患者 少年有他的山海​关注收录于 · JUC-Java并发编程从挖坑到入土全解2 人赞同了该文章金丝雀发布（Canary Release） 和 灰度发布（Gray Release） 都是渐进式软件发布策略，核心目标是通过 小范围验证 降低全量发布的风险。但它们在核心定义、实现方式以及适用场景存在一些差异，这篇文章就给你具体对比下～1. 定义与核心逻辑维度金丝雀发布灰度发布核心逻辑将新版本 逐步暴露给随机用户或流量（如按比例分流），通过监控逐步扩大范围。将新版本 定向发布给特定用户群体（如按用户ID、地理位置、设备类型等筛选），验证功能效果。类比类似矿工用金丝雀探测危险——先让“少量用户”充当试验品。类似画家在灰色画布上试笔——通过定向用户群体测试功能，观察“颜色”是否符合预期。侧重点稳定性验证（确保新版本在生产环境中运行正常）。业务效果验证（验证功能是否符合用…

## 126. App Store 灰度发布，提示全量发布问题 - 知乎

- URL: https://zhuanlan.zhihu.com/p/1941283219581416799
- Skill hints: `cn-mobile-feature-flags`
- Headings: App Store 灰度发布，提示全量发布问题; 推荐阅读; 怎样才是真正的灰度发布？; 详解微服务应用灰度发布最佳实践; 灰度瘦身攻略 灰度瘦身方法详解; 基于Dubbo的灰度发布
- Excerpt: ​直答82消息99+私信创作中心App Store 灰度发布，提示全量发布问题App Store 灰度发布，提示全量发布问题小宋成长录程序员小宋，在职场，玩副业，日更短文，十年为期 我是程序员小宋，左手写代码构建稳定系统，右手写文章探索一人企业。日更500+天，邀请你一起见证一个普通IP的成长之路。​关注他1 人赞同了该文章分享一个 App Store 灰度发布的问题iOS App 一般会选择按 7 天周期灰度发布，如果 7 天内，发布新版本，上个版本可以选择全量发布，也可以暂停一般如果没什么大问题，就会选择先全量，再发布新版本，这时候新版本就会出现如图的弹窗，文案显示的是让我们确认是否要全量发布，实际显示的按钮，只有「取消」可以点击，另一个按钮显示「正在发布」这是个平台的 bug，选择「取消」就行#iOS开发发布于 2025-08-19 23:40・浙江App StoreiOS 开发Ansys Workbench三种典型计算方法分享【建议收藏】导读：过盈配合问题是应力分析中一类常见的问题。在ANSYS Workbench中可以通过多种方法计算过盈配合应力，本文通过一个典型算例，对三种…

## 127. 国家标准《移动智能终端信息无障碍通用规范》发布，研究会专家参与起草 - 知乎

- URL: https://zhuanlan.zhihu.com/p/1961177476492419940
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-navigation`, `cn-mobile-a11y`
- Headings: 国家标准《移动智能终端信息无障碍通用规范》发布，研究会专家参与起草; 《移动智能终端信息无障碍通用规范》概述; 研究会多次参与无障碍/适老化相关政策、标准制定; 推荐阅读; 智能终端走进日常生活以后，网络需要做什么; 什么是智能网; 关于一号双终端（eSIM业务）的事; 何小鹏：PC到移动是逆风，移动到PC是顺风
- Excerpt: ​直答82消息99+私信创作中心国家标准《移动智能终端信息无障碍通用规范》发布，研究会专家参与起草国家标准《移动智能终端信息无障碍通用规范》发布，研究会专家参与起草联谛信息无障碍让每个人都能通过科技平等享受现代文明 综合的信息无障碍解决方案团队，部分专家2005年开始研究此领域，已深耕20年，多次被《人民日报》《人民政协报》等央媒报道。​关注1 人赞同了该文章8月29日，由全国信息技术标准化技术委员会(SAC/TC28)提出并归口，国家市场监督管理总局、国家标准化管理委员会联合发布、深圳市信息无障碍研究会专家参与起草的国家标准《GB/T 46070-2025移动智能终端信息无障碍通用规范》正式发布，该标准将于2026年3月1日起正式实施。《移动智能终端信息无障碍通用规范》概述本次出台的国家标准——《移动智能终端信息无障碍通用规范》旨在为移动智能终端的设计、开发和测试提供技术要求，以帮助特定用户(包括残疾人、老年人和其他用户)更加便捷、无障碍地使用终端产品。图：标准封面适用范围：面向特定用户的移动智能终端信息无障碍设计、开发。技术要求：涵盖基本功能、文字编辑、交互操作、辅助功能、语音助手…

## 128. Android 17 要下狠手了：无障碍服务 API 将被严格限制 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2022298788321077224
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-observability`
- Headings: Android 17 要下狠手了：无障碍服务 API 将被严格限制; AccessibilityService 到底能干什么; Android 17 Beta 2 怎么限制的; 哪些应用会受影响; 为什么 Google 要这么做; 对开发者的影响; 写在最后; 推荐阅读
- Excerpt: ​直答82消息99+私信创作中心Android 17 要下狠手了：无障碍服务 API 将被严格限制Android 17 要下狠手了：无障碍服务 API 将被严格限制Android技术圈​互联网行业 Android 工程师​关注他7 人赞同了该文章本文首发于公众号“Android技术圈”http://weixin.qq.com/r/mp/JEiYgHjE1SWqrTzj9x02 (二维码自动识别)用过 Android 的开发者都知道，AccessibilityService 是个"神奇"的 API。说它是无障碍服务吧，确实是——帮视障用户读屏、语音操控手机，这是它的本职工作。但现实是，大量 App 拿它来干别的事：自动抢红包、自动点击广告、模拟用户操作、监控屏幕内容……甚至有恶意软件借它窃取密码。Google 终于忍不了了。Android 17 Beta 2 开始，开启高级保护模式后，非无障碍类应用将被直接禁止调用 AccessibilityService API。AccessibilityService 到底能干什么先说说为什么这个 API 这么"香"。AccessibilitySer…

## 129. 软件项目灰度发布怎么做？一文讲清适用场景 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2046919251462828159
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-networking`, `cn-mobile-security`
- Headings: 软件项目灰度发布怎么做？一文讲清适用场景; 一、什么是灰度发布，先判断它是不是你的正确选择; 二、哪些软件项目最需要灰度发布，适用场景怎么判断; 1. 面向用户的功能改版和业务流程调整; 2. 涉及复杂依赖的后端服务升级; 3. 多端兼容性敏感的客户端或终端软件; 4. 算法、规则、配置类上线; 三、灰度发布怎么做，完整实施步骤要抓住这4步
- Excerpt: ​直答82消息99+私信创作中心软件项目灰度发布怎么做？一文讲清适用场景软件项目灰度发布怎么做？一文讲清适用场景爱吃鱼的小舅宝藏工具聚集地，为你寻找好用的效率工具​关注灰度发布不是“先发给一小部分人试试”这么简单，它是一套控制变更风险、验证真实环境、逐步放量的发布方法。软件项目要把灰度发布做好，关键不在技术名词，而在三件事：先判断是否适合灰度，再设计分批策略和回滚机制，最后用明确指标决定“继续放量、暂停观察还是立即撤回”。如果这三步没做清，灰度很容易变成把风险拖长，而不是把风险降下来。很多团队灰度发布失败，不是不会配流量，而是把它当成上线动作，而不是一套决策机制。真正有效的灰度发布，必须回答四个问题：这次变更值不值得灰度、灰给谁、看什么、出了问题怎么收回来。把这四件事讲透，适用场景、实施步骤和风险控制也就清楚了。一、什么是灰度发布，先判断它是不是你的正确选择灰度发布的核心，是把原本一次性全量生效的变更，拆成多个受控阶段，让新版本只影响一部分流量、用户、设备、地区或业务对象，在真实生产环境中验证后再逐步扩大范围。它和测试环境验证不同，因为它面对的是真实用户、真实数据、真实链路；它和一次性…

## 130. PatchHub —— 130+ App 验证、稳定运行五年多的 iOS 热更新平台，现已支持灰度发布 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2056313630002516397
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-feature-flags`, `cn-mobile-design`
- Headings: PatchHub —— 130+ App 验证、稳定运行五年多的 iOS 热更新平台，现已支持灰度发布; 一、什么是 PatchHub？; 二、核心亮点; 🎯 灰度发布，安全可控; 🛡️ 130+ App 验证，审核零风险; 🔐 多层次安全保障; 📊 可视化仪表盘; 🧰 OC → Mango 代码一键转换
- Excerpt: ​直答82消息99+私信创作中心PatchHub —— 130+ App 验证、稳定运行五年多的 iOS 热更新平台，现已支持灰度发布PatchHub —— 130+ App 验证、稳定运行五年多的 iOS 热更新平台，现已支持灰度发布PatchHub​关注PatchHub 是一站式 iOS 热更新管理平台，从 2020 年上线至今已稳定运行五年多，累计发布 60+ 版本迭代。作者公司为 130+ 个客户 App 接入热更新后提审上架，历次审核及后续版本更新，从未因热更新被拒，为众多 iOS 开发者提供安全、高效、便捷的热修复补丁管理服务。官网地址：https://patchhub.top/mangofix/index一、什么是 PatchHub？在 iOS 开发生态中，App Store 审核周期长、线上 Bug 修复慢一直是个痛点。PatchHub 正是为此而生——它提供了一整套补丁管理后台，让你无需重新发版，就能快速修复线上问题。简单来说：你只需写好修复代码（Mango 脚本），上传到 PatchHub，客户端 SDK 就会自动拉取并执行，Bug 秒修，用户无感。 💡 真实案例：…

## 131. 端侧模型多端部署实战：从格式转换到灰度发布，Web 和移动端统一部署流水线 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2074061720323207786
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-feature-flags`, `cn-mobile-error-ux`
- Headings: 端侧模型多端部署实战：从格式转换到灰度发布，Web 和移动端统一部署流水线; 先说背景; 核心挑战：多端部署要解决三个问题; Step 1：模型格式转换; 为什么要转; 边界说明; Step 2：多端推理后端适配; 选型策略
- Excerpt: ​直答82消息99+私信创作中心端侧模型多端部署实战：从格式转换到灰度发布，Web 和移动端统一部署流水线端侧模型多端部署实战：从格式转换到灰度发布，Web 和移动端统一部署流水线小四的小六一个干了半辈子、快失业的IT民工... ...​关注他摘要： 产品从 Web 端扩展到移动端之后，同一个模型、同一段输入，移动端推理结果和 Web 端对不上——评测通过率从九成出头掉到七成多。本文从格式转换、多端适配、加载优化、灰度发布到版本管理，分享一套 Web + 移动端统一部署流水线的搭建过程，以及我在每个环节踩过的坑。先说背景产品上线之后，反馈来得比预期快——用户说"电脑上用得挺好，手机上有吗？"当时我们只在 Web 端做了推理，用 Transformers.js 2.17.2 加载量化后的模型，跑在 WebGPU 上。用户量不大时问题不大，但移动端的需求一冒出来，事情就变了。第一版部署完，我拿手机测了一下，同一个模型、同一段输入，移动端推理结果和 Web 端对不上。不是差一点点，是差得离谱——Web 端生成结果的评测通过率九成出头，移动端掉到了七成多。排查了三天，发现表面上是一个问题，实际…

## 132. iOS无障碍优化： 如何解决模态弹窗的底层焦点穿透问题 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2082487623348704498
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-navigation`, `cn-mobile-a11y`, `cn-mobile-ux-budget`
- Headings: iOS无障碍优化： 如何解决模态弹窗的底层焦点穿透问题; iOS无障碍优化： 如何解决模态弹窗的底层焦点穿透问题; 一、 VoiceOver是什麽; 二、 典型场景： 购物程序的搜索介面，筛选弹框打开後，依然能流览到被遮罩的底层商品元素; 三、为什麽视觉覆盖了，VoiceOver还能聚焦流览？; 四、 焦点穿透会造成什么问题？; 五、 如何解决？; 第一步：告诉VoiceOver“这是一个模态对话窗”
- Excerpt: ​直答82消息99+私信创作中心iOS无障碍优化： 如何解决模态弹窗的底层焦点穿透问题iOS无障碍优化： 如何解决模态弹窗的底层焦点穿透问题张赐荣​视障者、资深无障碍体验设计师、信息无障碍解决方案研发专家 张赐荣，视障者，信息无障碍解决方案研发专家。多年来，深耕于Web/PC/移动端可及性研究与实践工作，对跨平台无障碍解决方案拥有深刻的独特理论和丰富的实战经验。精通视障用户体验交互设计，致力于用技术解决无障碍问题。始终坚信“科技让生活更美好”。 个人网站： www.prc.cx ​关注他1 人赞同了该文章iOS无障碍优化： 如何解决模态弹窗的底层焦点穿透问题今天和大家聊一个在iOS无障碍开发中特别容易被忽视的问题，如何屏蔽模态弹框以外的底层焦点。这个问题说起来简单，但真正踩过坑的人都知道，它背後牵扯到无障碍树、模态语义、焦点管理一连串东西。本文就用一个实际案例，带你深入理解模态弹框的可访问性焦点管理设计。一、 VoiceOver是什麽VoiceOver是苹果系统内置的萤幕播读程序，辅助视障人士操作手机、电脑，Apple 的所有设备都有该功能，包括iPhone、iPad、Mac、Appl…

## 133. Android 无障碍风险这么大，为什么厂商不直接删掉？ - 知乎

- URL: https://zhuanlan.zhihu.com/p/2085850995792294438
- Skill hints: `cn-mobile-navigation`, `cn-mobile-security`, `cn-mobile-a11y`, `cn-mobile-error-ux`, `cn-mobile-design`
- Headings: Android 无障碍风险这么大，为什么厂商不直接删掉？; 为什么不关无障碍; 专用手机; iPhone 的做法; 权限正在收紧; 去留不是二选一; 推荐阅读; Android N无需Root，批量切换唤醒
- Excerpt: ​直答82消息99+私信创作中心Android 无障碍风险这么大，为什么厂商不直接删掉？首发于老江说风控Android 无障碍风险这么大，为什么厂商不直接删掉？beilu jiang​湖南大学 应用经济学硕士​关注他收录于 · 老江说风控2 人赞同了该文章看一些手机诈骗案例时，会发现一个共同点。骗子让受害者安装 App 之后，往往会在电话里继续指导：打开手机设置，找到“无障碍”，找到刚才安装的软件，再把对应的服务打开。如果系统弹出安全警告，还会提前告诉你：“没事，这是正常提示，继续点确认就行。”为什么 App 都已经装好了，还要受害者再去系统设置里做这一步？因为这一步非常关键。安装只是把 App 放进手机。无障碍服务开启以后，这个 App 才可能获得普通软件没有的界面观察和操作能力：读取屏幕上的内容，识别按钮和输入框，甚至替用户点击、滚动、填写文字。很多本来需要用户亲手完成的操作，App 就有能力代劳。这也是无障碍长期被恶意软件盯上的原因。可问题随之而来：既然这么危险，手机厂商为什么不直接把它删掉？ 本文所说的“无障碍”，均特指 Android 平台的无障碍服务。为什么不关无障碍原因得…

## 134. App在折叠屏手机上的无障碍：为何需专门测试 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2098512345785950928
- Skill hints: `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-a11y`
- Headings: App在折叠屏手机上的无障碍：为何需专门测试; 一、折叠屏手机逐步走向大众，障碍用户同样乐于尝试; 二、折叠屏带来的五类无障碍挑战（折叠屏场景下被放大或新增）; 推荐阅读; 2025年（4月）折叠屏手机挑选推荐攻略！有哪些值得买的折叠屏手机？折叠屏手机汇总点评！; 柔宇折叠屏手机简单使用体验感受; 折叠屏手机的 365 天：从品控翻车，到首销秒空; 折叠屏手机值不值得买？折叠屏发展到现在，技术是否成熟了？最新折叠屏选购指南丨华为、三星、OV、小米、荣耀折叠屏分享，剖析哪款折叠屏综合体验更佳！
- Excerpt: ​直答82消息99+私信创作中心App在折叠屏手机上的无障碍：为何需专门测试首发于信息无障碍App在折叠屏手机上的无障碍：为何需专门测试联谛信息无障碍研究院​已认证机构号​关注收录于 · 信息无障碍一、折叠屏手机逐步走向大众，障碍用户同样乐于尝试2026年10月23日，苹果首款折叠屏手机iPhone Duo正式发售。从2019年三星、华为上市折叠屏手机算起，小米、vivo、荣耀、OPPO等厂商陆续推出自己的折叠屏手机，这个品类已经进入第8年。图：苹果首款折叠屏手机iPhone Duo折叠屏手机正在从“小众”逐步走向“大众”，iPhone Duo的入局更将明显扩大折叠屏手机的用户规模。横向折叠、竖向折叠，Android、HarmonyOS、iOS三大操作系统……折叠屏手机的软硬件搭配形态越来越复杂——对普通用户，折叠带来的是更大的屏幕和更新的交互，关心的话题是铰链、折痕、续航；但对依赖读屏软件（即屏幕阅读器，如iOS的旁白、Android的TalkBack、HarmonyOS的屏幕朗读）的障碍用户/视障用户，折叠形态让原本已解决的无障碍问题换了面貌：例如，窗口尺寸与布局频繁变化、内外屏切…

## 135. APP 无障碍：加个长辈模式，不等于让所有人都能用 - 知乎

- URL: https://zhuanlan.zhihu.com/p/2112131332973373027
- Skill hints: `cn-mobile-client-state`, `cn-mobile-a11y`, `cn-mobile-feature-flags`
- Headings: APP 无障碍：加个长辈模式，不等于让所有人都能用; 一、语义层：读屏用户「看到」的是什么; 二、视觉层：字号、对比度、触控区域; 三、交互层：手势、动效与超时; 四、适老化：产品形态要单独设计; 五、合规：法条怎么写，标准怎么看; 六、测试：靠工具不够，靠读屏走一遍; 七、落地优先级
- Excerpt: ​直答82消息99+私信创作中心APP 无障碍：加个长辈模式，不等于让所有人都能用APP 无障碍：加个长辈模式，不等于让所有人都能用中犇科技软件开发​关注她内容疑似 AI 生成提到无障碍，多数团队第一反应是「做个长辈模式」：字号调大、按钮变粗、界面简化。这件事确实有用，但它只覆盖了视力下降的一部分用户。对于依赖读屏的视障用户，字号调到最大也没有意义——他们根本不看屏幕，而是听手机把界面内容念出来。如果你的 APP 里有个图标按钮，视觉上一眼就知道是「返回」，但没有写无障碍标签，读屏念出来可能是「按钮」，也可能是文件路径似的一串字符，用户完全不知道按下去会发生什么。这不是样式问题，改字号改不了，必须在代码里补语义。无障碍与适老化是两件事：适老化是产品形态，无障碍是工程能力。 前者可以靠一个开关实现，后者要散落在每一个控件、每一张图片、每一个自定义组件里。这篇从工程角度讲清楚：语义、视觉、交互三层各要做什么，合规怎么对齐，测试怎么落地。一、语义层：读屏用户「看到」的是什么读屏（iOS 的 VoiceOver、Android 的 TalkBack）不识别像素，它读取的是控件暴露出来的无障碍属…

## 136. PageAdmin开源网站无障碍/适老化工具条插件-让网站"看得清、听得懂" - 知乎

- URL: https://zhuanlan.zhihu.com/p/2112336515846125204
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-client-state`, `cn-mobile-a11y`
- Headings: PageAdmin开源网站无障碍/适老化工具条插件-让网站"看得清、听得懂"; ​两行代码，让网站"看得清、听得懂"; 效果预览; 它到底能做什么？; 👁 视觉辅助 · 看得更清楚; 📖 阅读辅助 · 读得更轻松; 🔊 语音朗读 · 听得明白; ⚙️ 贴心细节 · 用得顺手
- Excerpt: ​直答82消息99+私信创作中心PageAdmin开源网站无障碍/适老化工具条插件-让网站"看得清、听得懂"PageAdmin开源网站无障碍/适老化工具条插件-让网站"看得清、听得懂"Terry​关注她​两行代码，让网站"看得清、听得懂" PageAdmin开发团队：开箱即用的开源无障碍浏览工具条 · 15 项功能，覆盖视障与老年用户的核心需求 当我们流畅地刷着网页时，有这样一群人——视障人士、老年人、阅读障碍者——他们面对的，可能是密密麻麻的小字、对比度不足的配色、完全无法朗读的文字。信息无障碍，不是"额外优待"，而是每个人平等获取信息的权利。 近年来，政务与公共服务网站的适老化、无障碍改造已成刚性要求，但改造一套网站往往意味着不小的成本。有没有一种方式，不改一行业务代码，就能让网站"无障碍"起来？答案是：有。这款无障碍浏览插件，引入 1 个 JS + 1 个 CSS，就能为任意网页插上无障碍的翅膀——而且，它已经完全开源。效果预览开启后，页面顶部出现无障碍工具条（支持点击右上角「无障碍辅助浏览」按钮或按 Shift + O 展开）：它到底能做什么？插件在页面顶部生成一条无障碍工具条…

## 137. 移动应用无障碍测试指南：让每个人都能享受数字世界 - 知乎

- URL: https://zhuanlan.zhihu.com/p/21737020038
- Skill hints: `cn-mobile-navigation`, `cn-mobile-client-state`, `cn-mobile-security`, `cn-mobile-a11y`, `cn-mobile-error-ux`
- Headings: 移动应用无障碍测试指南：让每个人都能享受数字世界; 什么是移动无障碍性？; 移动无障碍性的重要性; 无障碍设计的关键原则; 移动无障碍标准和指南; 无障碍测试工具; 常见的无障碍性问题; 用户反馈在无障碍测试中的重要性
- Excerpt: ​直答82消息99+私信创作中心移动应用无障碍测试指南：让每个人都能享受数字世界移动应用无障碍测试指南：让每个人都能享受数字世界几维安全智慧云集，创见不凡。 智慧云集，创见不凡。 一套多场景AI工具集覆盖文档、测试、开发、模型推理。 全面提升工作效率与产品质量。 旗下产品：Lynx AI、云笺AI、Blackfoot。​关注在移动应用的设计与开发中，无障碍性是不可忽视的一项重要内容，它确保了所有用户，不论其身体能力如何，都能够无障碍地使用应用和获取信息。无论是视觉、听觉、运动能力还是认知能力有障碍的用户，均应被考虑在内。今天，我们来聊聊如何通过测试让你的移动应用更具无障碍性，保障每个用户都能顺畅体验。什么是移动无障碍性？移动无障碍性指的是在设计和开发移动应用时，考虑到各类障碍用户的需求。它不仅仅是为了符合某些法律规定，更是为了让所有用户，无论其是否存在某种障碍，都能平等地访问应用中的内容和服务。移动无障碍性的重要性1.法律和道德责任：在许多国家和地区，数字产品的无障碍性已成为法律要求，确保符合规定是每个开发者的责任。2.扩大用户群体：无障碍应用能触及到更多的用户群体，特别是那些被传统设…

## 138. 移动端信息无障碍技术方案全解：以手淘为例 - 知乎

- URL: https://zhuanlan.zhihu.com/p/250310289
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-a11y`, `cn-mobile-error-ux`
- Headings: 移动端信息无障碍技术方案全解：以手淘为例; 什么是无障碍？; 阿里无障碍的历程; DinamicX对无障碍的支持; ▐ 目标与定位; ▐ DinamicX; ▐ 技术方案; 系统原生的无障碍
- Excerpt: ​直答82消息99+私信创作中心移动端信息无障碍技术方案全解：以手淘为例移动端信息无障碍技术方案全解：以手淘为例阿里巴巴大淘宝技术​前端开发话题下的优秀答主​关注3 人赞同了该文章目前中国有1700多万视障人士，他们渴望购物，也希望在任何情况下都能平等的获取他们想要的信息，手淘作为全国最大的购物 App，我们也希望通过技术让视障消费者能更好的享受移动互联带来的便利，这既是公益，也是义务。本文将和大家分享手淘在使用 DinamicX 支持无障碍的技术方案，并给出了相关示例，希望对移动端开发者有所启发。什么是无障碍？无障碍范围很广，一般是指在发展过程中没有阻碍，活动能够顺利进行。比如给腿脚不便的人在一些公共场合比如火车站、机场、商场等地方设置无障碍电梯，无障碍厕所，或者给听觉障碍的人提供助听器等等。换句话说：为失能人士提供与非失能人士同等机会。这里所说的失能根据具体形式和严重程度各不相同，但主要可以分为四种：认知、视觉、听觉，以及活动能力。当然失能也分为两种永久性失能和情境性失能。永久性失能：视觉障碍、听觉障碍、坐轮椅或者行动不便等肢体障碍情境性失能：开车的时候试图用手机：汽车晃动导致情境…

## 139. Android如何提高后台进程存活率 - 知乎

- URL: https://zhuanlan.zhihu.com/p/27652674
- Skill hints: `cn-mobile-offline-sync`, `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-remote-state`
- Headings: Android如何提高后台进程存活率; 应用进程优先级; 提高进程优先级进程保活; 推荐阅读; 全面盘点当前Android后台保活方案的真实运行效果（截止2019年前）; Android 应用启动性能 | 延迟初始化; Android系统启动流程1 - 综述; 应用保活终极总结(二)：Android6.0及以上的保活实践(进程防杀篇)
- Excerpt: ​直答82消息99+私信创作中心Android如何提高后台进程存活率首发于程序员壹灯Android如何提高后台进程存活率壹灯面试更多文章首发在公众号《程序员壹灯》 工程师一枚​关注他收录于 · 程序员壹灯40 人赞同了该文章在Android系统中，应用进程停止运行有以下几个原因：1.用户主动退出； 2.Crash异常退出； 3.系统通过杀掉进程回收内存。其中，用户主动退出是合理行为；进程发生Crash后需要重新启动应用(有些情况会自动重启)。系统通过杀掉应用进程回收内存，理论上也是合理的行为。这里我们重点分析第三种情况。我们知道，Android有一个淘汰机制，即Android系统会根据应用的运行状态设置一个进程的优先级，然后根据系统整体内存使用状态进行调整，当内存占用达到一定阈值时，就需要把一些优先级低的进程杀掉，以保证其他进程能够有足够的内存使用。但是杀掉应用进程会对体验有较大的影响。如再次打开应用耗时会更长(冷启动)，如果能从最大程序上提高应用进程的存活率，可以提高热启动的概率，减少冷启动的概率，让用户更快进入应用。所以提高应用进程的存活率是非常有意义的。应用进程优先级在Andro…

## 140. 轻量化实现灰度发布落地的方案 - 知乎

- URL: https://zhuanlan.zhihu.com/p/565820494
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-observability`, `cn-mobile-feature-flags`, `cn-mobile-scaling-evolution`
- Headings: 轻量化实现灰度发布落地的方案; 什么是灰度？; 灰度发布和 AB Test 的区别; 1、AB Test; 灰度发布的优势; 1、提前获得使用反馈，缩减风险影响范围; 2、自定义规则引擎，精准控制内容投放; 灰度发布方案分析
- Excerpt: ​直答82消息99+私信创作中心轻量化实现灰度发布落地的方案首发于玩转AIG轻量化实现灰度发布落地的方案我会玩AI​互联网行业 从业人员​关注他收录于 · 玩转AIG1 人赞同了该文章前段时间业务组负责人提出因为合规原因，一个功能模块需要在 App 实现灰度发布，具体来讲就是要在不同的地域和用户等级开展差异化的活动内容展示。利用这个契机恶补了一些“灰度发布”相关的知识，顺势将其中有价值的一些内容梳理与大家进行分享。什么是灰度？要想了解这个问题就要先明白什么是灰度。灰度从字面意思理解就是存在于黑与白之间的一个平滑过渡的区域，所以说对于互联网产品来说，上线和未上线就是黑与白之分，而实现未上线功能平稳过渡的一种方式就叫做灰度发布。灰度发布又叫金丝雀发布，起源是，矿井工人发现，金丝雀对瓦斯气体很敏感，矿工会在下井之前，先放一只金丝雀到井中，如果金丝雀不叫了，就代表瓦斯浓度高。灰度发布和 AB Test 的区别和大部分人一样，我个人之前对灰度发布和 AB Test 存在一定的混淆，认为就是换了一种说法，但实际调研发现两者之间存在着本质上的区别。1、AB TestAB测试一般由产品经理和运营来主导…

## 141. 为何互联网大厂都在采用蓝绿发布、滚动发布、灰度发布？ - 知乎

- URL: https://zhuanlan.zhihu.com/p/597667814
- Skill hints: `cn-mobile-navigation`, `cn-mobile-feature-flags`, `cn-mobile-error-ux`
- Headings: 为何互联网大厂都在采用蓝绿发布、滚动发布、灰度发布？; 推荐阅读; 如何基于 Nacos 和 Sentinel ，实现灰度路由和流量防护一体化; 云原生下的灰度体系建设; Flutter 异常处理方案——灰度与降级; 云原生下的灰度体系建设
- Excerpt: ​直答82消息99+私信创作中心为何互联网大厂都在采用蓝绿发布、滚动发布、灰度发布？为何互联网大厂都在采用蓝绿发布、滚动发布、灰度发布？北大青鸟北大青鸟​关注5 人赞同了该文章在互联网软件的生产过程中有一环是必不可少的，那便是部署、发布。通过把代码部署在特定环境中，再对外向用户发布新功能。早期的时候互联网刚刚发展起来，涌入互联网的网民还比较少，服务器资源也比较昂贵、紧张，这时候的发布一般就是把旧版本下掉，然后再部署新版本，在发布期间，服务不可用。这样的体验其实不太好，因为发布期间我在这个应用上无法进行任何操作。但随着互联网的快速发展，尤其是云计算起来之后，服务器资源变得不再昂贵了，互联网企业们也更加的看重用户体验，要求7*24小时不停服提供服务，于是发布的方式也在演变，典型的发布方式包含蓝绿发布、滚动发布、灰度发布（金丝雀发布）。我们今天就来看看这些发布方式吧～·蓝绿发布在蓝绿发布中，部署服务的机器包含绿组机器、蓝组机器。在新版本上线之前，先将旧版本的代码部署在绿组机器上，然后把流量指向绿组机器，之后再把新版本代码部署在蓝组机器上，把指向绿组机器的流量再指回蓝组，发布过程如果出现问题，…

## 142. 原来小程序可以灵活实现灰度发布的运用 - 知乎

- URL: https://zhuanlan.zhihu.com/p/657803557
- Skill hints: `cn-mobile-runtime-perf`, `cn-mobile-app-lifecycle`, `cn-mobile-observability`, `cn-mobile-feature-flags`
- Headings: 原来小程序可以灵活实现灰度发布的运用; 引言; 什么是灰度发布？; 使用灰度发布的场景有哪些？; 在App开发时或者新功能上线时采用灰度发布有哪些优势？; 灰度发布对App用户的影响; 小程序也可以利用灰度发布来进行测试和验证新功能。; 灰度发布在企业中的应用
- Excerpt: ​直答82消息99+私信创作中心原来小程序可以灵活实现灰度发布的运用原来小程序可以灵活实现灰度发布的运用ROBOTGEEKER深圳湾旁不知名具身智能开发者​关注他1 人赞同了该文章引言在移动应用的开发过程中，灰度发布是一种非常常见的技术方案。通过灰度发布，开发者可以先将新版本的应用程序推广给少量用户，收集反馈和评估稳定性，然后再逐步扩大推广范围，以确保应用的质量和稳定性。本文将详细介绍什么是灰度发布，以及在App开发过程中如何使用灰度发布技术。什么是灰度发布？灰度发布（Gray Release）是一种逐步推广新版本应用程序的策略，即将新版本应用程序仅仅推广给一部分用户，观察新版本在小范围内的使用情况、反馈及其稳定性，再根据反馈结果逐步扩大发布范围，直到全量发布的过程。使用灰度发布的场景有哪些？1、应用程序开发 在应用程序的开发过程中，使用灰度发布技术可以在应用程序上线前，通过少量用户的试用来检验应用程序的功能，性能和用户体验等方面是否有问题，从而改进应用程序。2、新功能上线 在新功能上线时，使用灰度发布技术可以先将新功能推广给少量用户，以获得新功能的使用情况、反馈及其稳定性，从而决定是…

## 143. 如何轻量化实现灰度发布 - 知乎

- URL: https://zhuanlan.zhihu.com/p/669041996
- Skill hints: `cn-mobile-app-lifecycle`, `cn-mobile-client-state`, `cn-mobile-observability`, `cn-mobile-feature-flags`, `cn-mobile-scaling-evolution`
- Headings: 如何轻量化实现灰度发布; 什么是灰度？; 灰度发布和 AB Test 的区别; 1、AB Test; 2、灰度发布; 灰度发布的优势; 1、提前获得使用反馈，缩减风险影响范围; 2、自定义规则引擎，精准控制内容投放
- Excerpt: ​直答82消息99+私信创作中心如何轻量化实现灰度发布如何轻量化实现灰度发布知乎用户Lx9qBx深圳某大厂前端程序员​关注她什么是灰度？要想了解这个问题就要先明白什么是灰度。灰度从字面意思理解就是存在于黑与白之间的一个平滑过渡的区域，所以说对于互联网产品来说，上线和未上线就是黑与白之分，而实现未上线功能平稳过渡的一种方式就叫做灰度发布。灰度发布又叫金丝雀发布，起源是，矿井工人发现，金丝雀对瓦斯气体很敏感，矿工会在下井之前，先放一只金丝雀到井中，如果金丝雀不叫了，就代表瓦斯浓度高。前段时间业务组负责人提出因为合规原因，一个功能模块需要在 App 实现灰度发布，具体来讲就是要在不同的地域和用户等级开展差异化的活动内容展示。利用这个契机恶补了一些“灰度发布”相关的知识，顺势将其中有价值的一些内容梳理与大家进行分享灰度发布和 AB Test 的区别和大部分人一样，我个人之前对灰度发布和 AB Test 存在一定的混淆，认为就是换了一种说法，但实际调研发现两者之间存在着本质上的区别。1、AB TestAB测试一般由产品经理和运营来主导。它是把两种功能，或者两个版本，交给相同的用户来使用，看用户喜…

## 144. 详解微服务应用灰度发布最佳实践 - 知乎

- URL: https://zhuanlan.zhihu.com/p/706809517
- Skill hints: `cn-mobile-navigation`, `cn-mobile-security`, `cn-mobile-observability`, `cn-mobile-feature-flags`, `cn-mobile-design`
- Headings: 详解微服务应用灰度发布最佳实践; 灰度发布想解决什么问题; 1、传统软件研发的需求交付; 2、微服务架构下典型的需求交付流程; 3、进行灰度测试的必要性; 4、判断是否要进行灰度验证的参考条件; 灰度发布的四种场景; 1、简单分批
- Excerpt: ​直答82消息99+私信创作中心详解微服务应用灰度发布最佳实践详解微服务应用灰度发布最佳实践阿里云云原生专注内容原创，转载麻烦注明出处“知乎-阿里巴巴中间件”。 阿里巴巴中间件团队打理的知乎号，连接学术、生产实践和行业普及，技术输出载体。​关注7 人赞同了该文章作者：子丑本次分享是站在 DevOps 视角的灰度发布实践概述，主要内容包括以下四个方面：第一，灰度发布要解决的问题；第二，灰度发布的四种典型场景；第三，如何把灰度发布融入到应用的研发流程中，即把灰度发布与 DevOps 工作融合；第四，对于外部流量灰度场景，演示如何通过工具将其落地。灰度发布想解决什么问题1、传统软件研发的需求交付在早期的金融、电信等软件研发时，是不存在灰度发布的概念的，因为他们大多是全量上生产，测试过程耗时很长，且测试的单元不是各个微服务，而是整个的系统，以保证业务到达生产阶段后要尽可能的安全，不产生安全风险。在这种情况下，当业务到达生产阶段后，要回退或撤销成本很高也很难实现。因此，在传统软件的研发过程中，开发者大量的心智负担在于如何保证新版本进入生产阶段后风险足够低。2、微服务架构下典型的需求交付流程在微服…
