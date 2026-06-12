import os
from typing import List
from .schemas import AlertChannel, RiskLevel

try:
    from twilio.rest import Client
except ImportError:
    Client = None

class AlertService:
    """Service for sending multi-channel alerts (SMS, WhatsApp, Email)"""
    
    def __init__(self):
        # Twilio credentials from environment
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID', '')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN', '')
        self.twilio_phone = os.getenv('TWILIO_PHONE_NUMBER', '')
        self.whatsapp_number = os.getenv('TWILIO_WHATSAPP_NUMBER', 'whatsapp:+14155238886')
        
        self.client = None
        if Client and self.account_sid and self.auth_token:
            try:
                self.client = Client(self.account_sid, self.auth_token)
                print("✓ Twilio client initialized successfully")
            except Exception as e:
                print(f"⚠ Twilio initialization failed: {e}")
        elif not Client:
            print("⚠ Twilio package not installed. Running in simulation mode.")
    
    def send_alerts(
        self, 
        message: str, 
        phone_numbers: List[str], 
        channels: List[AlertChannel],
        risk_level: RiskLevel
    ) -> dict:
        """
        Send alerts through multiple channels
        
        Args:
            message: Alert message
            phone_numbers: List of worker phone numbers
            channels: List of channels to use (SMS, WhatsApp, etc.)
            risk_level: Risk level for prioritization
        
        Returns:
            dict with success status and details
        """
        results = {
            'sms_sent': 0,
            'whatsapp_sent': 0,
            'email_sent': 0,
            'siren_triggered': False,
            'failed': 0
        }
        
        # Add urgency prefix based on risk level
        if risk_level == RiskLevel.CRITICAL:
            message = f"🚨 CRITICAL ALERT 🚨\n{message}"
        elif risk_level == RiskLevel.HIGH:
            message = f"⚠️ HIGH RISK ALERT ⚠️\n{message}"
        elif risk_level == RiskLevel.MEDIUM:
            message = f"⚡ CAUTION ⚡\n{message}"
        
        # Send SMS
        if AlertChannel.SMS in channels:
            results['sms_sent'] = self._send_sms(message, phone_numbers)
        
        # Send WhatsApp
        if AlertChannel.WHATSAPP in channels:
            results['whatsapp_sent'] = self._send_whatsapp(message, phone_numbers)
        
        # Trigger siren for high/critical risk
        if AlertChannel.SIREN in channels and risk_level in [RiskLevel.HIGH, RiskLevel.CRITICAL]:
            results['siren_triggered'] = True
            print(f"🚨 SIREN TRIGGERED for {risk_level.value} risk level")
        
        return results
    
    def _send_sms(self, message: str, phone_numbers: List[str]) -> int:
        """Send SMS to list of phone numbers"""
        sent_count = 0
        
        if not self.client:
            print("⚠ SMS simulation mode (Twilio not configured)")
            # Simulate sending
            for phone in phone_numbers:
                print(f"📱 [SIMULATED SMS] To: {phone}\n   Message: {message[:50]}...")
                sent_count += 1
            return sent_count
        
        # Real SMS sending
        for phone in phone_numbers:
            try:
                message_obj = self.client.messages.create(
                    body=message,
                    from_=self.twilio_phone,
                    to=phone
                )
                print(f"✓ SMS sent to {phone}: {message_obj.sid}")
                sent_count += 1
            except Exception as e:
                print(f"✗ Failed to send SMS to {phone}: {e}")
        
        return sent_count
    
    def _send_whatsapp(self, message: str, phone_numbers: List[str]) -> int:
        """Send WhatsApp messages to list of phone numbers"""
        sent_count = 0
        
        if not self.client:
            print("⚠ WhatsApp simulation mode (Twilio not configured)")
            # Simulate sending
            for phone in phone_numbers:
                print(f"💬 [SIMULATED WhatsApp] To: {phone}\n   Message: {message[:50]}...")
                sent_count += 1
            return sent_count
        
        # Real WhatsApp sending
        for phone in phone_numbers:
            try:
                # Format phone number for WhatsApp
                whatsapp_to = f"whatsapp:{phone}" if not phone.startswith('whatsapp:') else phone
                
                message_obj = self.client.messages.create(
                    body=message,
                    from_=self.whatsapp_number,
                    to=whatsapp_to
                )
                print(f"✓ WhatsApp sent to {phone}: {message_obj.sid}")
                sent_count += 1
            except Exception as e:
                print(f"✗ Failed to send WhatsApp to {phone}: {e}")
        
        return sent_count
    
    def get_precautionary_measures(self, risk_level: RiskLevel, should_evacuate: bool) -> List[str]:
        """Get precautionary measures based on risk level"""
        
        if risk_level == RiskLevel.CRITICAL or should_evacuate:
            return [
                "🚨 EVACUATE IMMEDIATELY - This is not a drill",
                "1. Stop all work and machinery instantly",
                "2. Alert nearby workers using whistle/horn (3 short blasts)",
                "3. Move to designated safe assembly point (marked with green flags)",
                "4. Use buddy system - ensure no one is left behind",
                "5. Stay at least 200m away from danger zone",
                "6. Do NOT return until all-clear signal from safety officer",
                "7. Emergency contact: Safety Officer +91-XXXX-XXXX",
                "8. Medical emergency: Call 108 immediately"
            ]
        elif risk_level == RiskLevel.HIGH:
            return [
                "⚠️ HIGH RISK - Prepare for possible evacuation",
                "1. Reduce all heavy machinery operations by 50%",
                "2. Move non-essential personnel to safe zones",
                "3. Keep emergency exits clear and accessible",
                "4. Wear safety helmets and high-visibility vests at all times",
                "5. Establish communication with control room every 15 minutes",
                "6. Keep emergency equipment ready (first aid, fire extinguishers)",
                "7. Monitor for unusual sounds (cracking, rumbling)",
                "8. Be ready to evacuate on short notice"
            ]
        elif risk_level == RiskLevel.MEDIUM:
            return [
                "⚡ CAUTION - Increased monitoring required",
                "1. Limit operations in high-risk sectors",
                "2. Increase inspection frequency to every 2 hours",
                "3. Ensure all workers have communication devices",
                "4. Review evacuation routes with team",
                "5. Report any cracks, unusual vibrations, or rock movements",
                "6. Maintain safe distance from unstable slopes",
                "7. Keep emergency supplies accessible",
                "8. Stay alert and follow supervisor instructions"
            ]
        else:  # LOW
            return [
                "✅ LOW RISK - Normal operations with standard precautions",
                "1. Continue regular safety protocols",
                "2. Conduct routine inspections as scheduled",
                "3. Wear required PPE (helmet, boots, gloves)",
                "4. Report any safety concerns to supervisor",
                "5. Stay aware of your surroundings",
                "6. Know your nearest emergency exit",
                "7. Attend daily safety briefings",
                "8. Follow all standard operating procedures"
            ]


# Singleton instance
alert_service = AlertService()
