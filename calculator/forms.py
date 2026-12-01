from django import forms


class CalculationForm(forms.Form):
    first_number = forms.DecimalField(
        label='Pehla number',
        max_digits=30,
        decimal_places=10,
        widget=forms.NumberInput(attrs={'step': 'any', 'placeholder': 'Jaise 12.5'}),
    )
    operation = forms.ChoiceField(
        label='Operation',
        choices=(
            ('add', 'Jod (+)'),
            ('subtract', 'Ghatana (-)'),
            ('multiply', 'Guna (x)'),
            ('divide', 'Bhag (/)'),
        ),
    )
    second_number = forms.DecimalField(
        label='Doosra number',
        max_digits=30,
        decimal_places=10,
        widget=forms.NumberInput(attrs={'step': 'any', 'placeholder': 'Jaise 2'}),
    )
