from django.shortcuts import render

from .forms import CalculationForm


def calculate(request):
    result = None
    form = CalculationForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        first_number = form.cleaned_data['first_number']
        second_number = form.cleaned_data['second_number']
        operation = form.cleaned_data['operation']

        if operation == 'add':
            result = first_number + second_number
        elif operation == 'subtract':
            result = first_number - second_number
        elif operation == 'multiply':
            result = first_number * second_number
        elif second_number == 0:
            form.add_error('second_number', 'Zero se divide nahi kar sakte.')
        else:
            result = first_number / second_number

        if result is not None:
            result = format(result, 'f')
            if '.' in result:
                result = result.rstrip('0').rstrip('.')

    return render(request, 'calculator/index.html', {'form': form, 'result': result})
