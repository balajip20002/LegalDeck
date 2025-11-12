import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'legaldeck.settings')
django.setup()

from accounts.models import User
from lawyers.models import LawyerProfile

def seed_data():
    # Create sample clients
    client1, _ = User.objects.get_or_create(
        email='client1@example.com',
        defaults={
            'first_name': 'John',
            'last_name': 'Doe',
            'role': 'CLIENT',
            'phone': '+1234567890',
            'address': '123 Main St, City, State'
        }
    )
    if not client1.password:
        client1.set_password('client123')
        client1.save()
    
    client2, _ = User.objects.get_or_create(
        email='client2@example.com',
        defaults={
            'first_name': 'Jane',
            'last_name': 'Smith',
            'role': 'CLIENT',
            'phone': '+1234567891',
            'address': '456 Oak Ave, City, State'
        }
    )
    if not client2.password:
        client2.set_password('client123')
        client2.save()
    
    # Create sample lawyers
    lawyer1_user, _ = User.objects.get_or_create(
        email='lawyer1@example.com',
        defaults={
            'first_name': 'Robert',
            'last_name': 'Johnson',
            'role': 'LAWYER',
            'phone': '+1234567892',
            'address': '789 Legal Blvd, City, State'
        }
    )
    if not lawyer1_user.password:
        lawyer1_user.set_password('lawyer123')
        lawyer1_user.save()
    
    lawyer1_profile, _ = LawyerProfile.objects.get_or_create(
        user=lawyer1_user,
        defaults={
            'specialization': 'CRIMINAL',
            'experience_years': 10,
            'bar_number': 'BAR001',
            'bio': 'Experienced criminal defense attorney with 10 years of practice.',
            'hourly_rate': 150.00,
            'location': 'New York, NY',
            'languages': ['English', 'Spanish'],
            'education': ['JD from Harvard Law School'],
            'certifications': ['Certified Criminal Defense Attorney'],
            'rating': 4.8,
            'total_reviews': 25,
            'is_verified': True,
            'is_available': True
        }
    )
    
    lawyer2_user, _ = User.objects.get_or_create(
        email='lawyer2@example.com',
        defaults={
            'first_name': 'Sarah',
            'last_name': 'Williams',
            'role': 'LAWYER',
            'phone': '+1234567893',
            'address': '321 Corporate Way, City, State'
        }
    )
    if not lawyer2_user.password:
        lawyer2_user.set_password('lawyer123')
        lawyer2_user.save()
    
    lawyer2_profile, _ = LawyerProfile.objects.get_or_create(
        user=lawyer2_user,
        defaults={
            'specialization': 'CORPORATE',
            'experience_years': 8,
            'bar_number': 'BAR002',
            'bio': 'Corporate law specialist focusing on mergers and acquisitions.',
            'hourly_rate': 200.00,
            'location': 'San Francisco, CA',
            'languages': ['English', 'French'],
            'education': ['JD from Stanford Law School', 'MBA from Wharton'],
            'certifications': ['Corporate Law Certification'],
            'rating': 4.9,
            'total_reviews': 40,
            'is_verified': True,
            'is_available': True
        }
    )
    
    lawyer3_user, _ = User.objects.get_or_create(
        email='lawyer3@example.com',
        defaults={
            'first_name': 'Michael',
            'last_name': 'Brown',
            'role': 'LAWYER',
            'phone': '+1234567894',
            'address': '654 Family Court, City, State'
        }
    )
    if not lawyer3_user.password:
        lawyer3_user.set_password('lawyer123')
        lawyer3_user.save()
    
    lawyer3_profile, _ = LawyerProfile.objects.get_or_create(
        user=lawyer3_user,
        defaults={
            'specialization': 'FAMILY',
            'experience_years': 5,
            'bar_number': 'BAR003',
            'bio': 'Family law attorney specializing in divorce and custody cases.',
            'hourly_rate': 120.00,
            'location': 'Los Angeles, CA',
            'languages': ['English'],
            'education': ['JD from UCLA School of Law'],
            'certifications': ['Family Law Specialist'],
            'rating': 4.7,
            'total_reviews': 18,
            'is_verified': True,
            'is_available': True
        }
    )
    
    # Create 10 Indian lawyers
    indian_lawyers = [
        {
            'email': 'adv.rajesh@example.com',
            'first_name': 'Rajesh',
            'last_name': 'Kumar',
            'phone': '+91-9876543210',
            'address': '123 MG Road, Bangalore, Karnataka',
            'specialization': 'CRIMINAL',
            'experience_years': 12,
            'bar_number': 'BAR-IND-001',
            'bio': 'Senior Criminal Defense Lawyer with expertise in Indian Penal Code. Practicing in Bangalore High Court.',
            'hourly_rate': 2500.00,
            'location': 'Bangalore, Karnataka, India',
            'languages': ['English', 'Hindi', 'Kannada'],
            'education': ['LLB from Bangalore University', 'LLM from NLSIU'],
            'certifications': ['Criminal Law Specialist'],
            'rating': 4.9,
            'total_reviews': 45,
        },
        {
            'email': 'adv.priya@example.com',
            'first_name': 'Priya',
            'last_name': 'Sharma',
            'phone': '+91-9876543211',
            'address': '456 Connaught Place, New Delhi',
            'specialization': 'CORPORATE',
            'experience_years': 15,
            'bar_number': 'BAR-IND-002',
            'bio': 'Corporate Law Expert specializing in M&A, IPOs, and Corporate Governance. Practicing in Delhi High Court.',
            'hourly_rate': 5000.00,
            'location': 'New Delhi, India',
            'languages': ['English', 'Hindi'],
            'education': ['LLB from Delhi University', 'LLM from Harvard Law School'],
            'certifications': ['Corporate Law Certification'],
            'rating': 4.8,
            'total_reviews': 62,
        },
        {
            'email': 'adv.amit@example.com',
            'first_name': 'Amit',
            'last_name': 'Patel',
            'phone': '+91-9876543212',
            'address': '789 Marine Drive, Mumbai, Maharashtra',
            'specialization': 'FAMILY',
            'experience_years': 8,
            'bar_number': 'BAR-IND-003',
            'bio': 'Family Law Specialist handling divorce, custody, and property disputes. Practicing in Mumbai High Court.',
            'hourly_rate': 3000.00,
            'location': 'Mumbai, Maharashtra, India',
            'languages': ['English', 'Hindi', 'Marathi', 'Gujarati'],
            'education': ['LLB from Mumbai University'],
            'certifications': ['Family Law Specialist'],
            'rating': 4.7,
            'total_reviews': 38,
        },
        {
            'email': 'adv.anita@example.com',
            'first_name': 'Anita',
            'last_name': 'Reddy',
            'phone': '+91-9876543213',
            'address': '321 Jubilee Hills, Hyderabad, Telangana',
            'specialization': 'REAL_ESTATE',
            'experience_years': 10,
            'bar_number': 'BAR-IND-004',
            'bio': 'Real Estate Law Expert with extensive experience in property disputes and land acquisition cases.',
            'hourly_rate': 3500.00,
            'location': 'Hyderabad, Telangana, India',
            'languages': ['English', 'Hindi', 'Telugu'],
            'education': ['LLB from Osmania University', 'LLM in Real Estate Law'],
            'certifications': ['Real Estate Law Certification'],
            'rating': 4.6,
            'total_reviews': 29,
        },
        {
            'email': 'adv.vikram@example.com',
            'first_name': 'Vikram',
            'last_name': 'Singh',
            'phone': '+91-9876543214',
            'address': '654 Park Street, Kolkata, West Bengal',
            'specialization': 'INTELLECTUAL_PROPERTY',
            'experience_years': 7,
            'bar_number': 'BAR-IND-005',
            'bio': 'IP Law Specialist handling patents, trademarks, and copyright cases. Expert in Indian IP laws.',
            'hourly_rate': 4000.00,
            'location': 'Kolkata, West Bengal, India',
            'languages': ['English', 'Hindi', 'Bengali'],
            'education': ['LLB from Calcutta University', 'LLM in IP Law'],
            'certifications': ['IP Law Specialist'],
            'rating': 4.8,
            'total_reviews': 33,
        },
        {
            'email': 'adv.meera@example.com',
            'first_name': 'Meera',
            'last_name': 'Nair',
            'phone': '+91-9876543215',
            'address': '987 MG Road, Chennai, Tamil Nadu',
            'specialization': 'TAX',
            'experience_years': 14,
            'bar_number': 'BAR-IND-006',
            'bio': 'Tax Law Expert specializing in Income Tax, GST, and Corporate Tax matters. Practicing in Chennai.',
            'hourly_rate': 4500.00,
            'location': 'Chennai, Tamil Nadu, India',
            'languages': ['English', 'Hindi', 'Tamil'],
            'education': ['LLB from Madras University', 'CA', 'LLM in Tax Law'],
            'certifications': ['Tax Law Specialist', 'Chartered Accountant'],
            'rating': 4.9,
            'total_reviews': 51,
        },
        {
            'email': 'adv.rahul@example.com',
            'first_name': 'Rahul',
            'last_name': 'Gupta',
            'phone': '+91-9876543216',
            'address': '147 Sector 18, Noida, Uttar Pradesh',
            'specialization': 'LABOR',
            'experience_years': 9,
            'bar_number': 'BAR-IND-007',
            'bio': 'Labor Law Specialist handling employment disputes, labor relations, and compliance matters.',
            'hourly_rate': 2800.00,
            'location': 'Noida, Uttar Pradesh, India',
            'languages': ['English', 'Hindi'],
            'education': ['LLB from Delhi University'],
            'certifications': ['Labor Law Specialist'],
            'rating': 4.5,
            'total_reviews': 27,
        },
        {
            'email': 'adv.kavita@example.com',
            'first_name': 'Kavita',
            'last_name': 'Desai',
            'phone': '+91-9876543217',
            'address': '258 Law Garden, Ahmedabad, Gujarat',
            'specialization': 'IMMIGRATION',
            'experience_years': 6,
            'bar_number': 'BAR-IND-008',
            'bio': 'Immigration Law Expert helping with visas, work permits, and citizenship matters.',
            'hourly_rate': 3200.00,
            'location': 'Ahmedabad, Gujarat, India',
            'languages': ['English', 'Hindi', 'Gujarati'],
            'education': ['LLB from Gujarat University'],
            'certifications': ['Immigration Law Specialist'],
            'rating': 4.7,
            'total_reviews': 22,
        },
        {
            'email': 'adv.sanjay@example.com',
            'first_name': 'Sanjay',
            'last_name': 'Malhotra',
            'phone': '+91-9876543218',
            'address': '369 Civil Lines, Jaipur, Rajasthan',
            'specialization': 'CIVIL',
            'experience_years': 11,
            'bar_number': 'BAR-IND-009',
            'bio': 'Civil Law Expert handling contract disputes, property matters, and civil litigation.',
            'hourly_rate': 2700.00,
            'location': 'Jaipur, Rajasthan, India',
            'languages': ['English', 'Hindi', 'Rajasthani'],
            'education': ['LLB from Rajasthan University'],
            'certifications': ['Civil Law Specialist'],
            'rating': 4.6,
            'total_reviews': 35,
        },
        {
            'email': 'adv.neha@example.com',
            'first_name': 'Neha',
            'last_name': 'Joshi',
            'phone': '+91-9876543219',
            'address': '741 Koregaon Park, Pune, Maharashtra',
            'specialization': 'CORPORATE',
            'experience_years': 13,
            'bar_number': 'BAR-IND-010',
            'bio': 'Corporate Law Expert with expertise in company law, compliance, and corporate governance.',
            'hourly_rate': 4800.00,
            'location': 'Pune, Maharashtra, India',
            'languages': ['English', 'Hindi', 'Marathi'],
            'education': ['LLB from Pune University', 'LLM in Corporate Law'],
            'certifications': ['Corporate Law Certification'],
            'rating': 4.8,
            'total_reviews': 48,
        },
    ]
    
    for lawyer_data in indian_lawyers:
        user, _ = User.objects.get_or_create(
            email=lawyer_data['email'],
            defaults={
                'first_name': lawyer_data['first_name'],
                'last_name': lawyer_data['last_name'],
                'role': 'LAWYER',
                'phone': lawyer_data['phone'],
                'address': lawyer_data['address']
            }
        )
        if not user.password:
            user.set_password('lawyer123')
            user.save()
        
        LawyerProfile.objects.get_or_create(
            user=user,
            defaults={
                'specialization': lawyer_data['specialization'],
                'experience_years': lawyer_data['experience_years'],
                'bar_number': lawyer_data['bar_number'],
                'bio': lawyer_data['bio'],
                'hourly_rate': lawyer_data['hourly_rate'],
                'location': lawyer_data['location'],
                'languages': lawyer_data['languages'],
                'education': lawyer_data['education'],
                'certifications': lawyer_data['certifications'],
                'rating': lawyer_data['rating'],
                'total_reviews': lawyer_data['total_reviews'],
                'is_verified': True,
                'is_available': True
            }
        )
    
    print("Seed data created successfully!")
    print(f"Created {User.objects.filter(role='CLIENT').count()} clients")
    print(f"Created {User.objects.filter(role='LAWYER').count()} lawyers")
    print(f"Created {LawyerProfile.objects.count()} lawyer profiles")

if __name__ == '__main__':
    seed_data()

