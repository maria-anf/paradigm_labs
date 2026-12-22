from behave import given, when, then  # с пом-ю библ-ки behave связываем рус-е предложения из lab5.feature с ф-ми python, кот-е вып-т проверки
from prototype import Rhombus


@given("создан ромб со стороной 5 и высотой 4")
def create_rhombus(context):
    context.figure = Rhombus(5, 4)


@when("вычисляется площадь ромба")
def calculate_area(context):
    context.area = context.figure.area()


@then("площадь должна быть равна 20")
def check_area(context):
    assert context.area == 20


@when("вычисляется периметр ромба")
def calculate_perimeter(context):
    context.perimeter = context.figure.perimeter()


@then("периметр должен быть равен 20")
def check_perimeter(context):
    assert context.perimeter == 20


@when("создается копия ромба")
def copy_rhombus(context):
    context.new_figure = context.figure.clone()


@then("копия должна быть отдельным объектом")
def check_copy(context):
    assert context.new_figure is not context.figure