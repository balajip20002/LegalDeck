import { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { consultationsAPI, chatAPI, paymentsAPI } from '../services/api';
import { isLawyer, isClient } from '../utils/auth';
import { FiCalendar, FiClock, FiCheckCircle, FiXCircle, FiVideo, FiDollarSign } from 'react-icons/fi';

const ConsultationDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [consultation, setConsultation] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchConsultation();
  }, [id]);

  const fetchConsultation = async () => {
    try {
      const response = await consultationsAPI.get(id);
      setConsultation(response.data);
    } catch (err) {
      console.error('Error fetching consultation:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleAccept = async () => {
    try {
      await consultationsAPI.accept(id);
      fetchConsultation();
    } catch (err) {
      alert('Error accepting consultation');
    }
  };

  const handleReject = async () => {
    try {
      await consultationsAPI.reject(id);
      fetchConsultation();
    } catch (err) {
      alert('Error rejecting consultation');
    }
  };

  const handleJoinVideo = async () => {
    try {
      const response = await chatAPI.generateRoom({ consultation_id: id });
      navigate(`/video-chat/${response.data.room_token}`);
    } catch (err) {
      alert('Error generating video room');
    }
  };

  const handlePayment = async () => {
    try {
      const response = await paymentsAPI.create({ consultation_id: id });
      navigate(`/payment/${id}`);
    } catch (err) {
      alert('Error creating payment');
    }
  };

  if (loading) {
    return <div className="max-w-7xl mx-auto px-4 py-8">Loading...</div>;
  }

  if (!consultation) {
    return <div className="max-w-7xl mx-auto px-4 py-8">Consultation not found</div>;
  }

  const getStatusColor = (status) => {
    switch (status) {
      case 'ACCEPTED':
        return 'bg-green-100 text-green-800';
      case 'PENDING':
        return 'bg-yellow-100 text-yellow-800';
      case 'REJECTED':
        return 'bg-red-100 text-red-800';
      case 'COMPLETED':
        return 'bg-blue-100 text-blue-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="bg-white rounded-lg shadow-lg p-8">
        <div className="flex items-start justify-between mb-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{consultation.subject}</h1>
            <span className={`mt-2 inline-block px-3 py-1 rounded-full text-sm font-medium ${getStatusColor(consultation.status)}`}>
              {consultation.status}
            </span>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <div>
            <h3 className="font-semibold text-gray-900 mb-2">Details</h3>
            <div className="space-y-2 text-gray-700">
              <div className="flex items-center">
                <FiCalendar className="mr-2" />
                <span>{new Date(consultation.scheduled_at).toLocaleString()}</span>
              </div>
              <div className="flex items-center">
                <FiClock className="mr-2" />
                <span>{consultation.duration_minutes} minutes</span>
              </div>
              {isClient() && consultation.lawyer_details && (
                <div>
                  <span className="font-medium">Lawyer: </span>
                  <span>{consultation.lawyer_details.name}</span>
                </div>
              )}
              {isLawyer() && consultation.client_details && (
                <div>
                  <span className="font-medium">Client: </span>
                  <span>{consultation.client_details.first_name} {consultation.client_details.last_name}</span>
                </div>
              )}
            </div>
          </div>
          <div>
            <h3 className="font-semibold text-gray-900 mb-2">Description</h3>
            <p className="text-gray-700">{consultation.description}</p>
          </div>
        </div>

        {consultation.notes && (
          <div className="mb-6">
            <h3 className="font-semibold text-gray-900 mb-2">Notes</h3>
            <p className="text-gray-700">{consultation.notes}</p>
          </div>
        )}

        <div className="flex flex-wrap gap-4 mt-8">
          {isLawyer() && consultation.status === 'PENDING' && (
            <>
              <button
                onClick={handleAccept}
                className="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition flex items-center"
              >
                <FiCheckCircle className="mr-2" />
                Accept
              </button>
              <button
                onClick={handleReject}
                className="px-6 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition flex items-center"
              >
                <FiXCircle className="mr-2" />
                Reject
              </button>
            </>
          )}
          {consultation.status === 'ACCEPTED' && (
            <button
              onClick={handleJoinVideo}
              className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition flex items-center"
            >
              <FiVideo className="mr-2" />
              Join Video Call
            </button>
          )}
          {isClient() && consultation.status === 'ACCEPTED' && (
            <button
              onClick={handlePayment}
              className="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition flex items-center"
            >
              <FiDollarSign className="mr-2" />
              Make Payment
            </button>
          )}
          <Link
            to={`/documents/${id}`}
            className="px-6 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700 transition"
          >
            View Documents
          </Link>
        </div>
      </div>
    </div>
  );
};

export default ConsultationDetail;

