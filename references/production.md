# 制作指南

在仓库根目录运行。Python 3.9+，仅需标准库。把工作文件放在 _local 下，先审阅片段再打开预览。工具不会上传文件，外链图片会由浏览器请求。

```sh
python scripts/cards.py build --out out assets/01-basic.html assets/02-flow.html
python scripts/cards.py build --out out/scene --urls _local/urls.json assets/layers.html
python scripts/cards.py diff _local/before.txt _local/after.txt
```

图片映射使用原始 HTTPS 地址，例如 `{"back":"https://example.org/back.jpg","front":"https://example.org/front.png"}`。示例域名仅用于说明，请换成自己有权使用的素材。将模板里的双花括号字段映射为 URL。不要公开带签名或追踪参数的配置。diff 只做结构摘要，不判断像素、事件命中和手机行为。

## 分层

将 viewBox 对应到画稿。保持底板和前景同宽高比，空底板上不留运动物残影。透明 PNG 检查白边；裁剪顶点按 x/原宽、y/原高折算到百分比。每个运动组使用独立背景，先核对无动画时能否显示。

- 光影：底图是亮态，叠加暗色遮罩，点击让遮罩 opacity 降到 0。若需要移动光束，可另做倾斜半透明路径。
- 搬运：按入场、接触、抬起、倾倒、离场统一 keyTimes。嵌套平移时，子组每一帧使用目标位移减父组绝对位移。勿把这个规则直接用于含旋转或缩放的坐标系。
- 花开：在每个花心建立局部坐标，花瓣从中心向外展开。延迟动画要确保每个目标都收到点击事件，兄弟组不会自动共享点击。嵌套组的透明度相乘。
- 热区：透明对象也可能拦截点击。装饰层使用 pointer-events="none"，实际触发目标保留可点击面积。手机上验证滚动与误触。
- 导入：打开生成的复制页，点复制，在 135 的 HTML 源码模式粘贴片段，切回可视化、保存重开并手机预览。只有某一项失效就单独测试该片段。注意长文截断、图床过期和不同帐号的图片转换差异。

不要把不可信 HTML 当作安全输入。脚本的基础检查不构成完整净化器。发布前排查隐藏链接、署名、图片元数据和本地文件路径。
