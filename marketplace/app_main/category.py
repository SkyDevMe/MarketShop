from app_main.models import Category


def get_category_list(request):
    category_list = Category.objects.filter(is_active='a')
    cat_arkhive = Category.objects.filter(is_active='b')
    return {'category': category_list, 'arkhive': cat_arkhive}
