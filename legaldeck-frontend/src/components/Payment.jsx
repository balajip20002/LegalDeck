import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { QRCodeSVG } from 'qrcode.react';
import { paymentsAPI, consultationsAPI } from '../services/api';
import { FiDollarSign, FiCheckCircle } from 'react-icons/fi';

const Payment = () => {
  const { consultationId } = useParams();
  const navigate = useNavigate();
  const [payment, setPayment] = useState(null);
  const [consultation, setConsultation] = useState(null);
  const [loading, setLoading] = useState(true);
  const [scanned, setScanned] = useState(false);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const consultationResponse = await consultationsAPI.get(consultationId);
      setConsultation(consultationResponse.data);

      // Create payment if not exists
      try {
        const paymentResponse = await paymentsAPI.create({ consultation_id: consultationId });
        setPayment(paymentResponse.data);
      } catch (err) {
        // Payment might already exist, try to fetch it
        const paymentsResponse = await paymentsAPI.list();
        const existingPayment = paymentsResponse.data.find(
          (p) => p.consultation === parseInt(consultationId)
        );
        if (existingPayment) {
          setPayment(existingPayment);
        }
      }
    } catch (err) {
      console.error('Error fetching data:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleScan = () => {
    setScanned(true);
    // Simulate payment verification
    setTimeout(async () => {
      try {
        await paymentsAPI.verify(payment.id);
        navigate(`/payment-success/${payment.id}`);
      } catch (err) {
        alert('Payment verification failed');
      }
    }, 2000);
  };

  if (loading) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="text-center">Loading...</div>
      </div>
    );
  }

  if (!payment || !consultation) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="text-center">Payment not found</div>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="card-gradient rounded-lg shadow-lg p-8 border border-white/20">
        <h1 className="text-3xl font-bold text-gray-900 mb-6">Payment</h1>

        <div className="mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-2">Consultation Details</h2>
          <p className="text-gray-700">{consultation.subject}</p>
          <p className="text-gray-600 text-sm mt-1">
            Scheduled: {new Date(consultation.scheduled_at).toLocaleString()}
          </p>
        </div>

        <div className="mb-6 p-4 bg-gray-50 rounded-lg">
          <div className="flex items-center justify-between mb-2">
            <span className="text-gray-700">Amount:</span>
            <span className="text-2xl font-bold text-gray-900 flex items-center">
              ₹{payment.amount?.toLocaleString('en-IN') || payment.amount}
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-gray-700">Status:</span>
            <span className={`px-3 py-1 rounded-full text-sm font-medium ${
              payment.status === 'COMPLETED' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'
            }`}>
              {payment.status}
            </span>
          </div>
        </div>

        {payment.status === 'PENDING' && (
          <div className="text-center">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">Scan QR Code to Pay</h3>
            <div className="flex justify-center mb-6">
              <div className="p-4 bg-white border-2 border-gray-200 rounded-lg">
                <QRCodeSVG value={payment.qr_code_data || `LEGALDECK|${payment.transaction_id}|${payment.amount}|${consultationId}`} size={256} />
              </div>
            </div>
            <p className="text-gray-600 mb-4">
              Scan this QR code with your payment app to complete the transaction
            </p>
            <button
              onClick={handleScan}
              disabled={scanned}
              className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition font-medium disabled:opacity-50 disabled:cursor-not-allowed flex items-center mx-auto"
            >
              {scanned ? (
                <>
                  <FiCheckCircle className="mr-2" />
                  Processing...
                </>
              ) : (
                'Simulate Payment'
              )}
            </button>
          </div>
        )}

        {payment.status === 'COMPLETED' && (
          <div className="text-center">
            <FiCheckCircle className="mx-auto h-16 w-16 text-green-500 mb-4" />
            <h3 className="text-xl font-semibold text-gray-900 mb-2">Payment Successful!</h3>
            <p className="text-gray-600 mb-4">Your payment has been processed successfully.</p>
            <button
              onClick={() => navigate('/dashboard')}
              className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
            >
              Go to Dashboard
            </button>
          </div>
        )}
      </div>
    </div>
  );
};

export default Payment;

