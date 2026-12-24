from django.db import models


class Transport(models.Model):
    TRANSPORT_TYPES = [
        ('scooter', 'Электросамокат'),
        ('bike', 'Обычный велосипед'),
        ('electric_bike', 'Электровелосипед'),
    ]

    serial_number = models.CharField(max_length=100, unique=True)
    transport_type = models.CharField(
        max_length=20,
        choices=TRANSPORT_TYPES
    )

    def __str__(self):
        return self.serial_number


class RentSession(models.Model):
    transport = models.ForeignKey(
        Transport,
        on_delete=models.CASCADE
    )
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
    total_cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Поездка {self.transport.serial_number}"
