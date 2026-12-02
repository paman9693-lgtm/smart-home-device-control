from django.test import TestCase
from django.urls import reverse

from .models import Device


class DeviceDashboardTests(TestCase):
    def test_dashboard_loads_with_empty_device_list(self):
        response = self.client.get(reverse('devices:dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Abhi koi device nahi hai')
        self.assertContains(response, 'Total devices')

    def test_add_device(self):
        response = self.client.post(reverse('devices:dashboard'), {
            'name': 'Bedroom light',
            'category': Device.Category.LIGHT,
        })

        self.assertRedirects(response, reverse('devices:dashboard'))
        device = Device.objects.get(name='Bedroom light')
        self.assertEqual(device.category, Device.Category.LIGHT)
        self.assertFalse(device.is_on)

    def test_device_can_be_turned_on_and_off(self):
        device = Device.objects.create(name='Fan', category=Device.Category.FAN)
        url = reverse('devices:set_device_state', args=[device.pk])

        response = self.client.post(url, {'action': 'on'})
        self.assertRedirects(response, reverse('devices:dashboard'))
        device.refresh_from_db()
        self.assertTrue(device.is_on)

        self.client.post(url, {'action': 'off'})
        device.refresh_from_db()
        self.assertFalse(device.is_on)

    def test_state_cannot_be_changed_with_get(self):
        device = Device.objects.create(name='TV', category=Device.Category.TV)

        response = self.client.get(
            reverse('devices:set_device_state', args=[device.pk]),
        )

        self.assertEqual(response.status_code, 405)
        device.refresh_from_db()
        self.assertFalse(device.is_on)

    def test_invalid_state_action_does_not_change_device(self):
        device = Device.objects.create(name='Lamp')

        response = self.client.post(
            reverse('devices:set_device_state', args=[device.pk]),
            {'action': 'toggle'},
        )

        self.assertRedirects(response, reverse('devices:dashboard'))
        device.refresh_from_db()
        self.assertFalse(device.is_on)
