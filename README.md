# 微信 SVG 互动推文 · WeChat SVG Interaction

把一幅静态插画做成读者可以点开的公众号故事。这个 Codex Skill 提供轻触、揭晓、局部重播和分层动画样例，也能帮你定位「浏览器能动，微信里没反应」的问题。

适合公众号编辑、设计师与开发者。面向 135 编辑器的 HTML 源码工作流。独立社区项目，与微信、135 编辑器无隶属关系。

## 扩展测试

[100 项手机预览记录与复现步骤](references/field-tests.md)涵盖属性动画、交互、图片分层与长文测试。另有[四种百叶叠化模板](assets/blinds.html)，需要自备两张图片。首次使用建议先运行下方的无外链基础卡。

## 先体验

下载仓库后在根目录运行以下命令，需要 Python 3.9 或更高版本，无需安装额外依赖。

```sh
python scripts/cards.py build --out out assets/01-basic.html assets/02-flow.html
```

打开生成的 **out/复制与预览.html**，点按钮复制需要的片段，粘贴到 135 编辑器的 HTML 源码模式。保存重开，再发送手机预览。普通粘贴可能把源码当成文本。复制页自身使用少量脚本，送入编辑器的示例不含 JavaScript。

## 作为 Codex Skill 使用

将含有 SKILL.md 的整个目录放入 Codex 技能目录，通常为 `~/.codex/skills/wechat-svg-interaction/`。已有同名技能时先比较差异。打开新会话，试试下面的指令。

> 使用 $wechat-svg-interaction 制作一张春日邀请函。点击信封露出一朵花，再点花展开祝福。交付 135 源码、可点击预览和静态备用文案。

也可单独使用 Python 工具，无需 Codex、公众号凭证或 API 密钥。

## 仓库导航

[25 张测试卡的说明](references/tests.md)覆盖基础动作、步骤交互、形状、时序和移动端布局。图片模板另需自备两个公开素材地址。

- [技能入口](SKILL.md) · 制作与交付流程
- [发布文案](RELEASE.md) · 版本摘要与项目简介
- [兼容性记录](references/compatibility.md) · 实测现象与降级方法
- [素材和图片分层](references/production.md) · 外部图片与故障诊断
- [提交反馈](CONTRIBUTING.md) · 只分享脱敏的最小样例

## 预览后动画丢失？

在本地保存前后两份源码，再运行下方命令。

```sh
python scripts/cards.py diff _local/before.txt _local/after.txt
```

它会比较动画数量、图片容器与悬空引用。不会上传源码，也不会代替手机测试。复杂场景优先检查移动后热区、透明遮挡、裁剪和编辑器重写。

## 使用边界

示例基于一条实际发布链路的经验重新编写，不是官方兼容性规范。请使用有权发布的素材。不要提交真实文章源码、带签名的图片链接、登录信息或含个人资料的截图。只在本地预览可信片段。

## 许可证

本项目采用 [MIT License](LICENSE)。使用或分发时请保留版权声明和许可文本。
