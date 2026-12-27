def duration_hours(energy_kwh, power_kw):
    if energy_kwh < 0 or power_kw <= 0:
        raise ValueError('Invalid energy or power')
    return energy_kwh / power_kw

if __name__ == '__main__':
    print(duration_hours(100,25))
