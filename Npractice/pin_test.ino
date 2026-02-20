int dp, dn;

void setup() {
  Serial.begin(9600);
  dn = 13;  //total no. of digital pins:
  
}

void loop() {
for (dp =0; dp <=  dn; dp++) 
  //    \\/ :
  // enter the pin number you want to start from  :
  {
    pinMode(dp,INPUT);
   int dps = digitalRead(dp);
   Serial.print("<");
    Serial.print(dp);
    Serial.print("-");
      Serial.print(dps);
        Serial.print("> ");
    delay(500);
    
    }
  Serial.println("  ");
}
