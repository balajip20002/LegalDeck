import { useEffect, useState } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { paymentsAPI } from '../services/api';
import { FiCheckCircle, FiHome } from 'react-icons/fi';

const PaymentSuccess = () => {
  const { paymentId } = useParams();
  const navigate = useNavigate();
  const [payment, setPayment] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchPayment();
  }, []);

  const fetchPayment = async () => {
    try {
      const response = await paymentsAPI.get(paymentId);
      setPayment(response.data);
    } catch (err) {
      console.error('Error fetching payment:', err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full bg-white rounded-lg shadow-lg p-8 text-center">
        <FiCheckCircle className="mx-auto h-16 w-16 text-green-500 mb-4" />
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Payment Successful!</h1>
        <p className="text-gray-600 mb-6">
          Your payment of ${payment?.amount} has been processed successfully.
        </p>
        {payment?.transaction_id && (
          <p className="text-sm text-gray-500 mb-6">
            Transaction ID: {payment.transaction_id}
          </p>
        )}
        <div className="space-y-4">
          <Link
            to="/dashboard"
            className="block w-full px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition font-medium flex items-center justify-center"
          >
            <FiHome className="mr-2" />
            Go to Dashboard
          </Link>
          {payment?.consultation && (
            <Link
              to={`/consultations/${payment.consultation}`}
              className="block w-full px-6 py-3 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition font-medium"
            >
              View Consultation
            </Link>
          )}
        </div>
      </div>
    </div>
  );
};

export default PaymentSuccess;

