import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { lawyersAPI, consultationsAPI } from '../services/api';
import { isClient } from '../utils/auth';
import { FiStar, FiMapPin, FiDollarSign, FiBriefcase, FiCalendar, FiCheckCircle } from 'react-icons/fi';

const LawyerProfile = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [lawyer, setLawyer] = useState(null);
  const [loading, setLoading] = useState(true);
  const [showBookingForm, setShowBookingForm] = useState(false);
  const [bookingData, setBookingData] = useState({
    subject: '',
    description: '',
    scheduled_at: '',
    duration_minutes: 60,
  });

  useEffect(() => {
    fetchLawyer();
  }, [id]);

  const fetchLawyer = async () => {
    try {
      const response = await lawyersAPI.get(id);
      setLawyer(response.data);
    } catch (err) {
      console.error('Error fetching lawyer:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleBookingSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await consultationsAPI.create({
        ...bookingData,
        lawyer_id: id,
      });
      navigate(`/consultations/${response.data.id}`);
    } catch (err) {
      alert('Error creating consultation: ' + (err.response?.data?.error || 'Unknown error'));
    }
  };

  if (loading) {
    return <div className="max-w-7xl mx-auto px-4 py-8">Loading...</div>;
  }

  if (!lawyer) {
    return <div className="max-w-7xl mx-auto px-4 py-8">Lawyer not found</div>;
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="card-gradient rounded-lg shadow-lg p-8 border border-white/20">
        <div className="flex items-start justify-between mb-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{lawyer.user?.first_name} {lawyer.user?.last_name}</h1>
            <p className="text-gray-600 mt-1">{lawyer.user?.email}</p>
          </div>
          {lawyer.is_verified && (
            <span className="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm font-medium flex items-center">
              <FiCheckCircle className="mr-1" />
              Verified
            </span>
          )}
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
          <div className="space-y-4">
            <div className="flex items-center text-gray-700">
              <FiBriefcase className="mr-3 text-blue-600" />
              <span className="font-medium">Specialization:</span>
              <span className="ml-2">{lawyer.specialization?.replace('_', ' ')}</span>
            </div>
            <div className="flex items-center text-gray-700">
              <FiMapPin className="mr-3 text-blue-600" />
              <span className="font-medium">Location:</span>
              <span className="ml-2">{lawyer.location}</span>
            </div>
            <div className="flex items-center text-gray-700">
              <FiStar className="mr-3 text-yellow-500" />
              <span className="font-medium">Rating:</span>
              <span className="ml-2">{lawyer.rating} ({lawyer.total_reviews} reviews)</span>
            </div>
            <div className="flex items-center text-gray-700">
              <FiDollarSign className="mr-3 text-blue-600" />
              <span className="font-medium">Hourly Rate:</span>
              <span className="ml-2">₹{lawyer.hourly_rate?.toLocaleString('en-IN') || lawyer.hourly_rate}/hr</span>
            </div>
            <div className="text-gray-700">
              <span className="font-medium">Experience:</span>
              <span className="ml-2">{lawyer.experience_years} years</span>
            </div>
          </div>
          <div>
            <h3 className="font-semibold text-gray-900 mb-2">Bio</h3>
            <p className="text-gray-600">{lawyer.bio || 'No bio available'}</p>
          </div>
        </div>

        {lawyer.languages && lawyer.languages.length > 0 && (
          <div className="mb-6">
            <h3 className="font-semibold text-gray-900 mb-2">Languages</h3>
            <div className="flex flex-wrap gap-2">
              {lawyer.languages.map((lang, idx) => (
                <span key={idx} className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm">
                  {lang}
                </span>
              ))}
            </div>
          </div>
        )}

        {isClient() && (
          <div className="mt-8">
            {!showBookingForm ? (
              <button
                onClick={() => setShowBookingForm(true)}
                className="px-6 py-3 btn-gradient-primary text-white rounded-lg hover-lift font-medium"
              >
                <FiCalendar className="inline mr-2" />
                Book Consultation
              </button>
            ) : (
              <form onSubmit={handleBookingSubmit} className="bg-gray-50 p-6 rounded-lg">
                <h3 className="text-xl font-semibold mb-4">Book a Consultation</h3>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">Subject</label>
                    <input
                      type="text"
                      required
                      value={bookingData.subject}
                      onChange={(e) => setBookingData({ ...bookingData, subject: e.target.value })}
                      className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-blue-500"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">Description</label>
                    <textarea
                      required
                      rows="4"
                      value={bookingData.description}
                      onChange={(e) => setBookingData({ ...bookingData, description: e.target.value })}
                      className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-blue-500"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">Date & Time</label>
                    <input
                      type="datetime-local"
                      required
                      value={bookingData.scheduled_at}
                      onChange={(e) => setBookingData({ ...bookingData, scheduled_at: e.target.value })}
                      className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-blue-500"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-1">Duration (minutes)</label>
                    <input
                      type="number"
                      required
                      min="30"
                      step="30"
                      value={bookingData.duration_minutes}
                      onChange={(e) => setBookingData({ ...bookingData, duration_minutes: parseInt(e.target.value) })}
                      className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-blue-500"
                    />
                  </div>
                  <div className="flex space-x-4">
                    <button
                      type="submit"
                      className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
                    >
                      Submit Booking
                    </button>
                    <button
                      type="button"
                      onClick={() => setShowBookingForm(false)}
                      className="px-6 py-2 bg-gray-300 text-gray-700 rounded-lg hover:bg-gray-400 transition"
                    >
                      Cancel
                    </button>
                  </div>
                </div>
              </form>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

export default LawyerProfile;

