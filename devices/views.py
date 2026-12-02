from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import DeviceForm
from .models import Device


def dashboard(request):
    form = DeviceForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        device = form.save()
        messages.success(request, f'{device.name} device add ho gaya.')
        return redirect('devices:dashboard')

    devices = Device.objects.all()
    device_count = devices.count()
    on_count = devices.filter(is_on=True).count()
    return render(request, 'devices/dashboard.html', {
        'form': form,
        'devices': devices,
        'device_count': device_count,
        'on_count': on_count,
        'off_count': device_count - on_count,
    })


@require_POST
def set_device_state(request, pk):
    device = get_object_or_404(Device, pk=pk)
    action = request.POST.get('action')
    if action not in ('on', 'off'):
        messages.error(request, 'Device ke liye valid on/off action chunein.')
        return redirect('devices:dashboard')

    device.is_on = action == 'on'
    device.save(update_fields=['is_on'])
    state = 'ON' if device.is_on else 'OFF'
    messages.success(request, f'{device.name} ab {state} hai.')
    return redirect('devices:dashboard')
