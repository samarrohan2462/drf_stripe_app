from .models import Payment

class PaymentRepository:
    @staticmethod
    def create_payment(user, checkout_id, amount, currency='usd'):
        return Payment.objects.create(
            user=user, stripe_checkout_id=checkout_id, amount=amount, currency=currency
        )

    @staticmethod
    def update_payment_status(checkout_id, status):
        payment = Payment.objects.filter(stripe_checkout_id=checkout_id).first()
        if payment:
            payment.status = status
            payment.save()
        return payment