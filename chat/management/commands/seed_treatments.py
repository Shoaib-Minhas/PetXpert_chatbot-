"""
Management command to seed the treatments table and custom user data.
Usage: python manage.py seed_treatments
"""
from django.core.management.base import BaseCommand
from chat.models import Treatment


class Command(BaseCommand):
    help = "Seed the treatments table with veterinary reference data"

    def handle(self, *args, **options):
        treatment_data = [
            # Skin Infection
            {
                "disease": "Skin Infection",
                "pet_type": "dog",
                "severity": "mild",
                "home_care": "Clean the affected area with warm water and pet-safe antiseptic. Apply a warm compress for 5-10 minutes twice daily. Keep the area dry and clean.",
                "medication": "Chlorhexidine or benzoyl peroxide shampoo (2-3x weekly). Over-the-counter hydrocortisone cream for itching (vet-approved only).",
                "when_to_see_vet": "If the area is spreading, oozing pus, has a foul odor, or your pet shows signs of pain or fever.",
                "prevention": "Regular grooming, hypoallergenic diet if food allergies are suspected, flea prevention year-round.",
            },
            {
                "disease": "Skin Infection",
                "pet_type": "cat",
                "severity": "mild",
                "home_care": "Clean with warm water. Do NOT use dog products on cats — many are toxic. Keep your cat indoors to prevent fighting (abscesses).",
                "medication": "Vet-prescribed topical antibiotic or antifungal only. Never use tea tree oil — toxic to cats.",
                "when_to_see_vet": "If there is swelling, discharge, or the cat stops eating. Cat bite abscesses need veterinary drainage.",
                "prevention": "Indoor lifestyle reduces fight wounds. Regular flea prevention. Stress reduction for over-grooming cats.",
            },
            # Ear Infection
            {
                "disease": "Ear Infection",
                "pet_type": "dog",
                "severity": "moderate",
                "home_care": "Clean visible outer ear with vet-approved ear cleaner on a cotton ball. Never insert cotton swabs into the ear canal. Keep water out of ears during baths.",
                "medication": "Vet-prescribed antibiotic or antifungal ear drops. Oral antibiotics for severe cases.",
                "when_to_see_vet": "Within 24-48 hours. Emergency if: loss of balance, circling, severe pain, bloody discharge.",
                "prevention": "Weekly ear checks. Dry ears thoroughly after swimming. Regular grooming for floppy-eared breeds.",
            },
            {
                "disease": "Ear Infection",
                "pet_type": "cat",
                "severity": "moderate",
                "home_care": "Gently clean visible ear with vet-approved cleaner. Ear mites are common in cats — look for dark, coffee-ground-like debris.",
                "medication": "Vet-prescribed ear drops (may include miticide for ear mites). Revolution/Stronghold for mite prevention.",
                "when_to_see_vet": "Within 24 hours if head tilting, loss of balance, or severe scratching.",
                "prevention": "Monthly parasite prevention that covers ear mites. Regular ear checks.",
            },
            # Eye Infection
            {
                "disease": "Eye Infection",
                "pet_type": None,
                "severity": "moderate",
                "home_care": "Gently wipe discharge from the eye with a warm, damp cloth (away from the eye). Use a separate cloth for each eye. Keep the face clean.",
                "medication": "Vet-prescribed antibiotic eye drops or ointment. Saline eye wash (sterile, preservative-free) for flushing debris. Antiviral medication for feline herpesvirus.",
                "when_to_see_vet": "Within 24 hours. Emergency if: sudden vision loss, eye protruding, severe swelling, or thick green/yellow discharge with pain.",
                "prevention": "Keep face clean. Manage underlying conditions (allergies, herpesvirus). Vaccination for preventable causes.",
            },
            # Parasites
            {
                "disease": "Parasites",
                "pet_type": None,
                "severity": "mild",
                "home_care": "Use a flea comb daily during infestation. Wash all pet bedding in hot water. Vacuum carpets and upholstery daily — dispose of vacuum bag immediately.",
                "medication": "Species-specific flea/tick preventive (monthly oral or topical). Deworming medication as directed by vet. NEVER use dog flea products on cats — permethrin is fatal to cats.",
                "when_to_see_vet": "Within 1-2 days for confirmed parasites. Emergency if: severe lethargy, pale gums, bloody diarrhea, or visible worms causing blockage.",
                "prevention": "Year-round parasite prevention for ALL pets, even indoor-only. Regular fecal exams (1-2x yearly). Clean up feces promptly from yard/litter box.",
            },
            # Digestive Issues
            {
                "disease": "Digestive Issues",
                "pet_type": None,
                "severity": "mild",
                "home_care": "Withhold food for 12-24 hours for adult pets (NEVER for puppies/kittens under 6 months). Offer small amounts of water or ice cubes. After fasting, introduce bland diet: boiled chicken + white rice (or plain pumpkin). Feed small, frequent meals.",
                "medication": "Probiotics formulated for pets. No human anti-diarrheal medication unless directed by vet. Pepcid (famotidine) only with vet approval and dosing.",
                "when_to_see_vet": "Within 24 hours if: vomiting + diarrhea together, blood in vomit or stool, lethargy. Emergency if: repeated vomiting (can't keep water down), suspected toxin, bloat, collapse.",
                "prevention": "No sudden diet changes — transition over 7-10 days. Keep toxic foods out of reach (chocolate, grapes, onions, xylitol). Avoid table scraps. Regular deworming.",
            },
        ]

        created = 0
        for data in treatment_data:
            treatment, is_new = Treatment.objects.get_or_create(
                disease=data["disease"],
                pet_type=data.get("pet_type"),
                severity=data["severity"],
                defaults=data,
            )
            if is_new:
                created += 1
            else:
                # Update existing
                for key, value in data.items():
                    setattr(treatment, key, value)
                treatment.save()
                created += 1

        self.stdout.write(self.style.SUCCESS(f"Seeded {created} treatment records."))
