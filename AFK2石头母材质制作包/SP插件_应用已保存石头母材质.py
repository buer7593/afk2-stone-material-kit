"""
Substance 3D Painter Python 插件：应用已保存的 AFK2 石头母材质

用途：
    这个插件不负责自动生成完整智能材质。
    你需要先按《SP石头母材质制作手册.md》手动搭好图层，并保存为智能材质：
        AFK2_石头母材质_v01

    之后把本文件复制到 Painter 的 Python 插件目录，用菜单快速把该智能材质
    插入到当前激活纹理集的图层栈顶部。

安装位置示例：
    C:\\Users\\你的用户名\\Documents\\Adobe\\Adobe Substance 3D Painter\\python\\plugins\\afk2_stone_master_apply\\init.py

使用：
    1. 重启 Substance 3D Painter。
    2. 打开项目，并确认资源库里能搜到 AFK2_石头母材质_v01。
    3. 菜单栏点击：AFK2工具 > 应用石头母材质到当前纹理集。

注意：
    Adobe Painter Python API 的图层栈接口会随版本变化。
    如果插入失败，请先在 Assets 资源窗口确认智能材质名称完全一致。
"""

import substance_painter as sp


try:
    from PySide6 import QtWidgets
except ImportError:
    from PySide2 import QtWidgets


PLUGIN_WIDGETS = []
SMART_MATERIAL_NAME = "AFK2_石头母材质_v01"


def _log(message):
    try:
        sp.logging.log(sp.logging.INFO, "AFK2石头母材质", message)
    except Exception:
        print("[AFK2石头母材质] " + message)


def _warn(message):
    try:
        sp.logging.log(sp.logging.WARNING, "AFK2石头母材质", message)
    except Exception:
        print("[AFK2石头母材质][警告] " + message)


def _find_smart_material():
    resources = sp.resource.search(SMART_MATERIAL_NAME)
    for resource in resources:
        try:
            gui_name = resource.gui_name()
            raw_name = resource.identifier().name
            if SMART_MATERIAL_NAME in (gui_name, raw_name):
                return resource
        except Exception:
            continue

    for resource in resources:
        try:
            if SMART_MATERIAL_NAME in resource.gui_name():
                return resource
        except Exception:
            continue

    return None


def apply_stone_master():
    if not sp.project.is_open():
        _warn("当前没有打开的 Painter 项目。")
        return

    resource = _find_smart_material()
    if resource is None:
        _warn("找不到智能材质：" + SMART_MATERIAL_NAME)
        _warn("请先手动创建并保存同名智能材质，然后确认资源库已刷新。")
        return

    try:
        stack = sp.textureset.get_active_stack()
        insert_position = sp.layerstack.InsertPosition.from_textureset_stack(stack)
        sp.layerstack.insert_smart_material(insert_position, resource.identifier())
        _log("已应用智能材质：" + SMART_MATERIAL_NAME)
    except Exception as error:
        _warn("应用智能材质失败：" + str(error))
        _warn("请确认当前纹理集可编辑，并查看 Painter 日志面板。")


def start_plugin():
    action = QtWidgets.QAction("应用石头母材质到当前纹理集")
    action.triggered.connect(apply_stone_master)
    sp.ui.add_action(sp.ui.ApplicationMenu, action)
    PLUGIN_WIDGETS.append(action)
    _log("插件已加载。")


def close_plugin():
    for widget in PLUGIN_WIDGETS:
        try:
            sp.ui.delete_ui_element(widget)
        except Exception:
            pass
    PLUGIN_WIDGETS.clear()
    _log("插件已卸载。")
