import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { consultationsAPI } from '../services/api';
import { isClient, isLawyer } from '../utils/auth';
import { FiCalendar, FiClock, FiCheckCircle, FiXCircle, FiAlertCircle } from 'react-icons/fi';

const Dashboard = ({ user }) => {
  const [consultations, setConsultations] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchConsultations();
  }, []);

  const fetchConsultations = async () => {
    try {
      const response = await consultationsAPI.upcoming();
      setConsultations(response.data);
    } catch (err) {
      console.error('Error fetching consultations:', err);
    } finally {
      setLoading(false);
    }
  };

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

  const getStatusIcon = (status) => {
    switch (status) {
      case 'ACCEPTED':
        return <FiCheckCircle className="text-green-600" />;
      case 'PENDING':
        return <FiClock className="text-yellow-600" />;
      case 'REJECTED':
        return <FiXCircle className="text-red-600" />;
      case 'COMPLETED':
        return <FiCheckCircle className="text-blue-600" />;
      default:
        return <FiAlertCircle className="text-gray-600" />;
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white drop-shadow-lg">
          Welcome back, {user?.first_name}!
        </h1>
        <p className="mt-2 text-white/90">
          {isClient() && 'Find lawyers and book consultations for your legal needs.'}
          {isLawyer() && 'Manage your consultations and help clients with their legal matters.'}
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="card-gradient rounded-lg shadow-lg p-6 border border-white/20 hover-lift">
          <div className="flex items-center">
            <div className="flex-shrink-0 bg-blue-100 rounded-md p-3">
              <FiCalendar className="h-6 w-6 text-blue-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-500">Upcoming</p>
              <p className="text-2xl font-semibold text-gray-900">
                {consultations.filter(c => c.status === 'ACCEPTED').length}
              </p>
            </div>
          </div>
        </div>
        <div className="card-gradient rounded-lg shadow-lg p-6 border border-white/20 hover-lift">
          <div className="flex items-center">
            <div className="flex-shrink-0 bg-yellow-100 rounded-md p-3">
              <FiClock className="h-6 w-6 text-yellow-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-500">Pending</p>
              <p className="text-2xl font-semibold text-gray-900">
                {consultations.filter(c => c.status === 'PENDING').length}
              </p>
            </div>
          </div>
        </div>
        <div className="card-gradient rounded-lg shadow-lg p-6 border border-white/20 hover-lift">
          <div className="flex items-center">
            <div className="flex-shrink-0 bg-blue-100 rounded-md p-3">
              <FiCheckCircle className="h-6 w-6 text-blue-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-500">Completed</p>
              <p className="text-2xl font-semibold text-gray-900">
                {consultations.filter(c => c.status === 'COMPLETED').length}
              </p>
            </div>
          </div>
        </div>
      </div>

      <div className="card-gradient rounded-lg shadow-lg border border-white/20">
        <div className="px-6 py-4 border-b border-gray-200">
          <h2 className="text-xl font-semibold text-gray-900">Upcoming Consultations</h2>
        </div>
        <div className="p-6">
          {loading ? (
            <p className="text-gray-500">Loading...</p>
          ) : consultations.length === 0 ? (
            <div className="text-center py-12">
              <FiCalendar className="mx-auto h-12 w-12 text-gray-400" />
              <h3 className="mt-2 text-sm font-medium text-gray-900">No consultations</h3>
              <p className="mt-1 text-sm text-gray-500">
                {isClient() && 'Get started by finding a lawyer.'}
                {isLawyer() && 'You have no upcoming consultations.'}
              </p>
              {isClient() && (
                <div className="mt-6">
                  <Link
                    to="/lawyers"
                    className="inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white btn-gradient-primary hover-lift"
                  >
                    Find Lawyers
                  </Link>
                </div>
              )}
            </div>
          ) : (
            <div className="space-y-4">
              {consultations.map((consultation) => (
                <Link
                  key={consultation.id}
                  to={`/consultations/${consultation.id}`}
                  className="block p-4 border border-gray-200 rounded-lg hover-lift card-gradient transition"
                >
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <h3 className="text-lg font-medium text-gray-900">{consultation.subject}</h3>
                      <p className="mt-1 text-sm text-gray-500">
                        {isClient() && `Lawyer: ${consultation.lawyer_name}`}
                        {isLawyer() && `Client: ${consultation.client_name}`}
                      </p>
                      <p className="mt-1 text-sm text-gray-500">
                        <FiCalendar className="inline mr-1" />
                        {new Date(consultation.scheduled_at).toLocaleString()}
                      </p>
                    </div>
                    <div className="flex items-center space-x-2">
                      <span className={`px-3 py-1 rounded-full text-xs font-medium flex items-center ${getStatusColor(consultation.status)}`}>
                        {getStatusIcon(consultation.status)}
                        <span className="ml-1">{consultation.status}</span>
                      </span>
                    </div>
                  </div>
                </Link>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Dashboard;

