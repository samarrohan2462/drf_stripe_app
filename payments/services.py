import stripe
from django.conf import settings
from .repositories import PaymentRepository

stripe.api_key = settings.STRIPE_SECRET_KEY

class PaymentService:
    @staticmethod
    def create_checkout_session(user, amount, currency='usd', success_url='http://localhost:8000/success', cancel_url='http://localhost:8000/cancel'):
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': currency,
                    'product_data': {
                        'name': 'Sample Product',
                    },
                    'unit_amount': amount,
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=success_url,
            cancel_url=cancel_url,
            customer_email=user.email,
        )
        PaymentRepository.create_payment(user, session.id, amount, currency)
        return session

    @staticmethod
    def handle_webhook(payload, sig_header, endpoint_secret):
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
        if event['type'] == 'checkout.session.completed':
            session = event['data']['object']
            PaymentRepository.update_payment_status(session['id'], 'completed')