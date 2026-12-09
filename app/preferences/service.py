class PreferencesService:
    def __init__(self,gateway):self.gateway=gateway
    def read(self):return self.gateway.profile()
    def save(self,profile):return self.gateway.save_profile(profile)
