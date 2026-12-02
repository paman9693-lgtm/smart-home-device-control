from django.test import TestCase
from django.urls import reverse


class CalculatorTests(TestCase):
    def test_homepage_loads(self):
        response = self.client.get(reverse('calculator:calculate'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Calculator')

    def test_basic_operations(self):
        cases = (
            ('add', '5'),
            ('subtract', '1'),
            ('multiply', '6'),
            ('divide', '1.5'),
        )

        for operation, expected in cases:
            with self.subTest(operation=operation):
                response = self.client.post(
                    reverse('calculator:calculate'),
                    {
                        'first_number': '3',
                        'operation': operation,
                        'second_number': '2',
                    },
                )

                self.assertEqual(response.status_code, 200)
                self.assertContains(response, f'<strong>{expected}</strong>', html=True)

    def test_division_by_zero_shows_validation_error(self):
        response = self.client.post(
            reverse('calculator:calculate'),
            {
                'first_number': '3',
                'operation': 'divide',
                'second_number': '0',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Zero se divide nahi kar sakte.')
        self.assertNotContains(response, '<strong>', html=True)

    def test_result_format_preserves_integer_zeroes_and_zero(self):
        cases = (
            ('5', 'multiply', '2', '10'),
            ('2', 'subtract', '2', '0'),
        )

        for first_number, operation, second_number, expected in cases:
            with self.subTest(expected=expected):
                response = self.client.post(
                    reverse('calculator:calculate'),
                    {
                        'first_number': first_number,
                        'operation': operation,
                        'second_number': second_number,
                    },
                )

                self.assertContains(response, f'<strong>{expected}</strong>', html=True)

    def test_invalid_operation_is_rejected(self):
        response = self.client.post(
            reverse('calculator:calculate'),
            {
                'first_number': '3',
                'operation': 'power',
                'second_number': '2',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Select a valid choice')
