from app.repositories.user_profile_repository import UserProfileRepository



class UserProfileService:

    @staticmethod
    def get_user_profile(user_id: str):
        return UserProfileRepository.get_user_profile(user_id)