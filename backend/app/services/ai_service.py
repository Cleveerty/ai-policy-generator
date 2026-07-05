import openai
from app.config import settings
from app.models.document import DocumentType


class AIService:
    """Service for AI-powered document generation."""
    
    def __init__(self):
        """Initialize AI service with OpenAI API key."""
        openai.api_key = settings.openai_api_key
    
    async def generate_document(
        self,
        document_type: DocumentType,
        user_inputs: dict,
        language: str = "en"
    ) -> str:
        """Generate document content using OpenAI."""
        
        prompts = {
            DocumentType.PRIVACY_POLICY: self._get_privacy_policy_prompt,
            DocumentType.TERMS_OF_SERVICE: self._get_terms_prompt,
            DocumentType.RETURN_POLICY: self._get_return_policy_prompt,
            DocumentType.COOKIE_POLICY: self._get_cookie_policy_prompt,
            DocumentType.DISCLAIMER: self._get_disclaimer_prompt,
            DocumentType.SERVICE_AGREEMENT: self._get_service_agreement_prompt,
        }
        
        prompt_func = prompts.get(document_type)
        if not prompt_func:
            raise ValueError(f"Unsupported document type: {document_type}")
        
        prompt = prompt_func(user_inputs, language)
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a professional legal document generator."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            
            return response.choices[0].message.content
        except Exception as e:
            raise Exception(f"Failed to generate document: {str(e)}")
    
    def _get_privacy_policy_prompt(self, inputs: dict, language: str) -> str:
        """Generate prompt for privacy policy."""
        company = inputs.get("company_name", "Your Company")
        return f"""Generate a comprehensive privacy policy in {language} for {company}. 
        Include sections on data collection, usage, protection, and user rights. 
        The policy should be professional and legally sound."""
    
    def _get_terms_prompt(self, inputs: dict, language: str) -> str:
        """Generate prompt for terms of service."""
        company = inputs.get("company_name", "Your Company")
        service = inputs.get("service_name", "your service")
        return f"""Generate comprehensive terms of service in {language} for {company}'s {service}.
        Include user responsibilities, liability limitations, and usage restrictions."""
    
    def _get_return_policy_prompt(self, inputs: dict, language: str) -> str:
        """Generate prompt for return policy."""
        company = inputs.get("company_name", "Your Company")
        return f"""Generate a clear return policy in {language} for {company}.
        Include timeframes, conditions, and processes for returns and refunds."""
    
    def _get_cookie_policy_prompt(self, inputs: dict, language: str) -> str:
        """Generate prompt for cookie policy."""
        company = inputs.get("company_name", "Your Company")
        return f"""Generate a cookie policy in {language} for {company}'s website.
        Explain what cookies are used, for what purposes, and how users can manage them."""
    
    def _get_disclaimer_prompt(self, inputs: dict, language: str) -> str:
        """Generate prompt for disclaimer."""
        content = inputs.get("content_type", "your content")
        return f"""Generate a professional disclaimer in {language} for {content}.
        Include limitations of liability and appropriate legal notices."""
    
    def _get_service_agreement_prompt(self, inputs: dict, language: str) -> str:
        """Generate prompt for service agreement."""
        company = inputs.get("company_name", "Your Company")
        service = inputs.get("service_name", "services")
        return f"""Generate a comprehensive service agreement in {language} between {company} and clients.
        Include payment terms, service levels, confidentiality, and termination clauses."""
