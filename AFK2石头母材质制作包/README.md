# AFK2 石头母材质制作包

这个目录用于落地 `AFK2_石头母材质_v01` 的 Substance 3D Painter 制作流程。

## 文件说明

- `SP石头母材质制作手册.md`：中文逐层制作说明。
- `AFK2石头母材质参数表.json`：可被工具或表格系统读取的参数清单。
- `验收清单.md`：SP 和 Unity 检查项。
- `SP插件_应用已保存石头母材质.py`：Painter Python 插件模板，用来快速应用已保存的智能材质。

## 推荐执行顺序

1. 在 SP 中打开一个石头测试模型。
2. 烘焙法线、世界空间法线、AO、曲率、位置、厚度。
3. 按 `SP石头母材质制作手册.md` 建立图层。
4. 满意后保存为智能材质：`AFK2_石头母材质_v01`。
5. 用 `验收清单.md` 测试 3 个不同石头模型。
6. 需要批量套材质时，把 `SP插件_应用已保存石头母材质.py` 复制为 Painter 插件目录里的 `init.py`。

## 插件安装示例

创建目录：

```text
C:\Users\你的用户名\Documents\Adobe\Adobe Substance 3D Painter\python\plugins\afk2_stone_master_apply
```

把 `SP插件_应用已保存石头母材质.py` 复制进去，并改名为：

```text
init.py
```

重启 SP 后，在菜单里运行插件。
