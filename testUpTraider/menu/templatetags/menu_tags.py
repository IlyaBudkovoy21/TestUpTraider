from django import template
from django.urls import reverse, NoReverseMatch
from django.core.cache import cache
from menu.models import MenuItem

register = template.Library()


@register.inclusion_tag('menu/menu.html', takes_context=True)
def draw_menu(context, menu_name):
    return _draw_menu(context, menu_name, 'menu/menu.html')


@register.inclusion_tag('menu/footer_menu.html', takes_context=True)
def draw_footer_menu(context, menu_name):
    return _draw_menu(context, menu_name, 'menu/footer_menu.html')


def _draw_menu(context, menu_name, template_name):
    request = context['request']
    current_url = request.path_info

    cache_key = f'menu_{menu_name}_{current_url}'
    cached_menu = cache.get(cache_key)

    if cached_menu:
        return {
            'menu_tree': cached_menu,
            'current_url': current_url,
            'menu_name': menu_name
        }

    items = MenuItem.objects.filter(menu_name=menu_name).select_related('parent')

    menu_dict = {}
    for item in items:
        menu_dict[item.id] = {
            'id': item.id,
            'name': item.name,
            'url': item.get_url(),
            'parent_id': item.parent_id,
            'children': []
        }

    menu_tree = []
    for item_id, item_data in menu_dict.items():
        if item_data['parent_id'] is None:
            menu_tree.append(item_data)
        else:
            parent = menu_dict.get(item_data['parent_id'])
            if parent:
                parent['children'].append(item_data)

    active_ids = set()
    for item_id, item_data in menu_dict.items():
        if item_data['url'] == current_url:
            active_ids.add(item_id)
            parent_id = item_data['parent_id']
            while parent_id:
                active_ids.add(parent_id)
                parent_id = menu_dict[parent_id]['parent_id']

    def mark_active_and_expanded(items):
        for item in items:
            item['active'] = item['id'] in active_ids
            item['expanded'] = item['active'] or any(
                child['id'] in active_ids for child in item['children']
            )
            mark_active_and_expanded(item['children'])

    mark_active_and_expanded(menu_tree)

    cache.set(cache_key, menu_tree, 3600)

    return {
        'menu_tree': menu_tree,
        'current_url': current_url,
        'menu_name': menu_name
    }