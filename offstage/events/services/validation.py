from events.models import EventRequirement


def validate_registration(applicant, event):

    requirements = event.requirements.filter(is_active=True)

    errors = []

    for requirement in requirements:

        if requirement.requirement_type == EventRequirement.RequirementType.UNIVERSITY:

            if requirement.operator == EventRequirement.Operator.EQUAL:

                if applicant.university != requirement.university:
                    errors.append("University does not match.")

        elif requirement.requirement_type == EventRequirement.RequirementType.PARTICIPANT_TYPE:

            if applicant.participant_type != requirement.participant_type:
                errors.append("Participant type does not match.")

        elif requirement.requirement_type == EventRequirement.RequirementType.GENDER:

            if applicant.gender != requirement.gender:
                errors.append("Gender does not match.")

        elif requirement.requirement_type == EventRequirement.RequirementType.ACADEMIC_YEAR:

            if applicant.academic_year != requirement.academic_year:
                errors.append("Academic year does not match.")

        elif requirement.requirement_type == EventRequirement.RequirementType.AGE:

            if requirement.operator == EventRequirement.Operator.GREATER_EQUAL:

                if applicant.age < requirement.number_value:
                    errors.append("Age is below minimum.")

            elif requirement.operator == EventRequirement.Operator.LESS_EQUAL:

                if applicant.age > requirement.number_value:
                    errors.append("Age exceeds maximum.")

    return {
        "eligible": len(errors) == 0,
        "errors": errors,
    }