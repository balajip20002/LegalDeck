import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { lawyersAPI } from '../services/api';
import { FiSearch, FiMapPin, FiStar, FiDollarSign, FiBriefcase } from 'react-icons/fi';

const LawyerList = () => {
  const [lawyers, setLawyers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filters, setFilters] = useState({
    specialization: '',
    location: '',
    min_rating: '',
    max_rate: '',
    search: '',
  });

  useEffect(() => {
    fetchLawyers();
  }, [filters]);

  const fetchLawyers = async () => {
    setLoading(true);
    try {
      const response = await lawyersAPI.search(filters);
      setLawyers(response.data.results || response.data);
    } catch (err) {
      console.error('Error fetching lawyers:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleFilterChange = (e) => {
    setFilters({
      ...filters,
      [e.target.name]: e.target.value,
    });
  };

  const specializations = [
    'CRIMINAL', 'CIVIL', 'CORPORATE', 'FAMILY', 'REAL_ESTATE',
    'INTELLECTUAL_PROPERTY', 'TAX', 'LABOR', 'IMMIGRATION', 'OTHER'
  ];

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-white drop-shadow-lg">Find a Lawyer</h1>
        <p className="mt-2 text-white/90">Search for lawyers by specialization, location, or rating</p>
      </div>

      <div className="card-gradient rounded-lg shadow-lg p-6 mb-8 border border-white/20">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Search</label>
            <div className="relative">
              <FiSearch className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400" />
              <input
                type="text"
                name="search"
                placeholder="Search lawyers..."
                value={filters.search}
                onChange={handleFilterChange}
                className="pl-10 w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-blue-500 focus:border-blue-500"
              />
            </div>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Specialization</label>
            <select
              name="specialization"
              value={filters.specialization}
              onChange={handleFilterChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-blue-500 focus:border-blue-500"
            >
              <option value="">All</option>
              {specializations.map((spec) => (
                <option key={spec} value={spec}>
                  {spec.replace('_', ' ')}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Location</label>
            <input
              type="text"
              name="location"
              placeholder="City, State"
              value={filters.location}
              onChange={handleFilterChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-blue-500 focus:border-blue-500"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Max Rate (₹/hr)</label>
            <input
              type="number"
              name="max_rate"
              placeholder="Max hourly rate in ₹"
              value={filters.max_rate}
              onChange={handleFilterChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-blue-500 focus:border-blue-500"
            />
          </div>
        </div>
      </div>

      {loading ? (
        <div className="text-center py-12">
          <p className="text-gray-500">Loading lawyers...</p>
        </div>
      ) : lawyers.length === 0 ? (
        <div className="text-center py-12 card-gradient rounded-lg shadow-lg border border-white/20">
          <FiBriefcase className="mx-auto h-12 w-12 text-gray-400" />
          <h3 className="mt-2 text-sm font-medium text-gray-900">No lawyers found</h3>
          <p className="mt-1 text-sm text-gray-500">Try adjusting your filters</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {lawyers.map((lawyer) => (
            <Link
              key={lawyer.id}
              to={`/lawyers/${lawyer.id}`}
              className="card-gradient rounded-lg shadow-lg hover-lift p-6 border border-white/20 transition-all duration-300"
            >
              <div className="flex items-start justify-between mb-4">
                <div>
                  <h3 className="text-xl font-semibold text-gray-900">{lawyer.name}</h3>
                  <p className="text-sm text-gray-500">{lawyer.email}</p>
                </div>
                {lawyer.is_verified && (
                  <span className="px-2 py-1 text-xs font-medium bg-green-100 text-green-800 rounded">
                    Verified
                  </span>
                )}
              </div>
              <div className="space-y-2">
                <div className="flex items-center text-sm text-gray-600">
                  <FiBriefcase className="mr-2" />
                  {lawyer.specialization.replace('_', ' ')}
                </div>
                <div className="flex items-center text-sm text-gray-600">
                  <FiMapPin className="mr-2" />
                  {lawyer.location}
                </div>
                <div className="flex items-center text-sm text-gray-600">
                  <FiStar className="mr-2 text-yellow-500" />
                  {lawyer.rating} ({lawyer.total_reviews} reviews)
                </div>
                <div className="flex items-center text-sm text-gray-600">
                  <FiDollarSign className="mr-2" />
                  ₹{lawyer.hourly_rate?.toLocaleString('en-IN') || lawyer.hourly_rate}/hr
                </div>
              </div>
              {lawyer.bio && (
                <p className="mt-4 text-sm text-gray-600 line-clamp-2">{lawyer.bio}</p>
              )}
            </Link>
          ))}
        </div>
      )}
    </div>
  );
};

export default LawyerList;

