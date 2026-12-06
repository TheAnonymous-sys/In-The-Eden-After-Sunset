# 日落伊甸园 · In the Eden After Sunset

> 本仓库为非官方兼容性维护 Fork，并非原作者发布的新版本。目前处于测试阶段。

## 原作者及上游信息

- 原作者：**再三棘**（[LooopSpiner](https://github.com/LooopSpiner)）
- 原始仓库：[In-The-Eden-After-Sunset](https://github.com/LooopSpiner/In-The-Eden-After-Sunset)
- 原作者公开的交流群：**390135062**（来自上游 README，当前群状态未经本仓库确认）
- 兼容性维护：[TheAnonymous-sys](https://github.com/TheAnonymous-sys)

原作的剧情、地图、动画与美术资源归原作者及相应贡献者所有。本 Fork 主要维护版本兼容性，不代表原作者的立场。原作介绍、历史说明及完整原作者留言见[上游 README](https://github.com/LooopSpiner/In-The-Eden-After-Sunset/blob/main/README.md)。

## 模组简介

本模组为伊甸小屋及室外场景添加地图、互动动画、扩展剧情和收音机等内容。本 Fork 保留原作内容，重点处理新版游戏与前置框架的兼容问题。

## 兼容环境

| 组件 | 目标版本 |
| --- | --- |
| DoL 本体 | 0.5.12.13 |
| 中文汉化（可选） | 1.0.1a |
| ModLoader | 2.101.1 |
| TweeReplacer | ^1.0.0 |
| ReplacePatcher | ^1.0.0 |
| [秋枫白桦框架（maplebirch）](https://github.com/MaplebirchLeaf/SCML-DOL-maplebirchFramework/releases/tag/maplebirch-release-v5.6.2) | 5.6.2 |

上述为目标测试环境，不表示已通过完整实机验证。暂不建议使用面向 DoL 0.5.13.8 的框架版本，也不建议同时加载旧简易框架。

## 安装与测试

1. 安装对应版本的游戏及 ModLoader。
2. 确认汉化（如需）、TweeReplacer、ReplacePatcher 和秋枫白桦框架已正确加载。
3. 如已有旧版，请先备份存档，避免重复加载两个版本。
4. 在本仓库 [Actions](https://github.com/TheAnonymous-sys/In-The-Eden-After-Sunset/actions) 的成功构建记录中获取测试构建（如有）；解开 Artifact 外层压缩包后，将内部 `.mod.zip` 导入 ModLoader。

非中文玩家不必安装中文汉化；部分新增内容可能仍为中文。

## 维护记录

- 2026-12-06：建立 DoL 0.5.12.13 兼容性维护分支，调整失效的文本匹配规则，更新前置框架依赖并增加自动构建检查。
- 当前状态：待实机测试。构建通过仅表示清单与文件完整性检查通过，不保证游戏运行正常。

原作者的历史更新记录请参阅上游 README。当前仍需检查文本替换是否正确命中以及旧存档兼容性。

## 问题反馈

本 Fork 的版本适配问题请提交到[本仓库 Issues](https://github.com/TheAnonymous-sys/In-The-Eden-After-Sunset/issues)。建议提供游戏、框架和模组版本、加载顺序、复现步骤及完整报错日志。不要将本 Fork 引入的问题归因于原作者。

原作者此前记录的已知问题包括动画偶发显示错误、夜间动画蒙版不同步、旧存档贴图异常，以及部分 iOS Safari 环境中的颜色渲染问题。这些问题尚未在当前版本中逐项复核。

## 原作者的二次修改与分发说明

根据上游 README，原作者允许修改代码及添加或修改贴图、分享使用截图；二次修改并上传时须注明原作者（再三棘）。未修改的原版不应重复上传，建议直接分享上游仓库链接。具体许可请参阅仓库 [LICENSE](LICENSE) 与上游 README。

## 致谢

根据原作者的致谢名单，感谢苯环、Lyoko-Jeremie、科尔、polyethylene、米谢利亚、狐千月；感谢剧情贡献者 Arcous、英文 README 翻译者 Reibies，以及原作者提及的模组群成员和收音机内容贡献者。

英文原版说明：[English README by Reibies](https://github.com/Reibies/In-The-Eden-After-Sunset/blob/main/README_EN.md)。

## English

This is an unofficial compatibility-maintenance fork of In the Eden After Sunset by 再三棘 (LooopSpiner). The target environment is DoL 0.5.12.13, ModLoader 2.101.1, and maplebirch 5.6.2, with TweeReplacer and ReplacePatcher 1.x. Chinese localization is optional. Runtime compatibility remains unverified. Please report fork-specific issues here; see the upstream repository for original credits, permissions, and documentation.
