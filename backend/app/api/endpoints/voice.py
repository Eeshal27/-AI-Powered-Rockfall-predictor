from fastapi import APIRouter
from fastapi.responses import FileResponse
import os
from ... import schemas

try:
    import pyttsx3
except ImportError:
    pyttsx3 = None

router = APIRouter()


@router.post("/query", response_model=schemas.VoiceResponse)
def process_voice_query(query: schemas.VoiceQuery):
    """
    AI Voice Assistant - Process natural language queries about mine safety
    Supports English, Hindi, and local languages
    """
    query_lower = query.query.lower()
    
    # Detect query intent and generate response
    if any(word in query_lower for word in ["risk", "safe", "danger", "खतरा", "सुरक्षित"]):
        # Risk status query
        mine_id = query.mine_id or "korba_mine_1"
        sector = query.sector or "Sector A"
        
        # Get current risk prediction (simulated)
        import random
        risk_percentage = round(random.uniform(20, 75), 1)
        
        if risk_percentage > 60:
            risk_level = "high"
            response_en = f"⚠️ High risk detected in {sector}. Current risk is {risk_percentage}%. Please follow safety protocols and be ready to evacuate if needed."
            response_hi = f"⚠️ {sector} में उच्च जोखिम का पता चला है। वर्तमान जोखिम {risk_percentage}% है। कृपया सुरक्षा प्रोटोकॉल का पालन करें।"
        elif risk_percentage > 30:
            risk_level = "medium"
            response_en = f"⚡ Medium risk in {sector}. Current risk is {risk_percentage}%. Stay alert and follow safety guidelines."
            response_hi = f"⚡ {sector} में मध्यम जोखिम। वर्तमान जोखिम {risk_percentage}% है। सतर्क रहें और सुरक्षा दिशानिर्देशों का पालन करें।"
        else:
            risk_level = "low"
            response_en = f"✅ Low risk in {sector}. Current risk is {risk_percentage}%. You are safe to continue normal operations."
            response_hi = f"✅ {sector} में कम जोखिम। वर्तमान जोखिम {risk_percentage}% है। आप सामान्य कार्य जारी रख सकते हैं।"
        
        response_text = response_hi if query.language == "hi" else response_en
        
        return schemas.VoiceResponse(
            text=response_text,
            audio_url=None,
            risk_data={
                "mine_id": mine_id,
                "sector": sector,
                "risk_percentage": risk_percentage,
                "risk_level": risk_level
            }
        )
    
    elif any(word in query_lower for word in ["evacuate", "leave", "निकासी", "भागो"]):
        # Evacuation query
        response_en = "🚨 If you hear the evacuation siren (3 short blasts), immediately stop work and move to the nearest assembly point marked with green flags. Stay at least 200m away from danger zones."
        response_hi = "🚨 यदि आप निकासी सायरन सुनते हैं (3 छोटी धमाके), तुरंत काम बंद करें और हरे झंडे से चिह्नित निकटतम सभा बिंदु पर जाएं। खतरे के क्षेत्रों से कम से कम 200 मीटर दूर रहें।"
        
        response_text = response_hi if query.language == "hi" else response_en
        
        return schemas.VoiceResponse(text=response_text, audio_url=None)
    
    elif any(word in query_lower for word in ["weather", "rain", "मौसम", "बारिश"]):
        # Weather query
        import random
        rainfall = round(random.uniform(0, 45), 1)
        
        response_en = f"🌧️ Current rainfall is {rainfall}mm in the last 24 hours. {'Heavy rain increases rockfall risk. Stay alert.' if rainfall > 30 else 'Weather conditions are normal.'}"
        response_hi = f"🌧️ पिछले 24 घंटों में वर्तमान वर्षा {rainfall}mm है। {'भारी बारिश से चट्टान गिरने का खतरा बढ़ जाता है। सतर्क रहें।' if rainfall > 30 else 'मौसम की स्थिति सामान्य है।'}"
        
        response_text = response_hi if query.language == "hi" else response_en
        
        return schemas.VoiceResponse(text=response_text, audio_url=None)
    
    elif any(word in query_lower for word in ["help", "emergency", "मदद", "आपातकाल"]):
        # Emergency help
        response_en = "🆘 For emergencies: Press the red SOS button on your device. Call safety Officer at +91-XXXX-XXXX. Medical emergency: Dial 108."
        response_hi = "🆘 आपात स्थिति के लिए: अपने डिवाइस पर लाल SOS बटन दबाएं। सुरक्षा अधिकारी को +91-XXXX-XXXX पर कॉल करें। चिकित्सा आपातकाल: 108 डायल करें।"
        
        response_text = response_hi if query.language == "hi" else response_en
        
        return schemas.VoiceResponse(text=response_text, audio_url=None)
    
    else:
        # Default response
        response_en = "I can help you with: risk status, evacuation procedures, weather conditions, and emergency contacts. What would you like to know?"
        response_hi = "मैं आपकी मदद कर सकता हूं: जोखिम स्थिति, निकासी प्रक्रिया, मौसम की स्थिति, और आपातकालीन संपर्क। आप क्या जानना चाहेंगे?"
        
        response_text = response_hi if query.language == "hi" else response_en
        
        return schemas.VoiceResponse(text=response_text, audio_url=None)


@router.get("/greeting")
def get_greeting():
    """Generate welcome greeting audio"""
    greeting_text = "Welcome to the Rockfall Sentinel. The current risk level is low. How can I assist you?"

    if pyttsx3 is None:
        return {"text": greeting_text, "audio_available": False}
    
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 150)
        output_path = "greeting.wav"  # Changed to WAV format
        engine.save_to_file(greeting_text, output_path)
        engine.runAndWait()
        
        if os.path.exists(output_path):
            return FileResponse(output_path, media_type="audio/wav", filename="greeting.wav")
    except Exception as e:
        print(f"Error generating audio: {e}")
    
    # Fallback to text response
    return {"text": greeting_text, "audio_available": False}