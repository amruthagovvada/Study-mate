# Chrome/Brave Browser Fix Guide

## Method 1: Clear All Chrome/Brave Data
1. Close Chrome/Brave completely
2. Press Windows + R
3. Type: %LOCALAPPDATA%\Google\Chrome\User Data
4. Rename "Default" folder to "Default_backup"
5. Restart Chrome/Brave
6. Try http://127.0.0.1:8503

## Method 2: Chrome Command Line Flags
Create a shortcut to Chrome with these flags:
--disable-web-security --disable-features=VizDisplayCompositor --disable-gpu --no-sandbox

## Method 3: Reset Chrome Settings
1. Chrome Settings > Advanced > Reset and clean up
2. "Restore settings to their original defaults"
3. Reset settings

## Method 4: Disable Extensions Completely
1. Chrome menu > More Tools > Extensions
2. Turn off ALL extensions
3. Restart Chrome
4. Test again

## Method 5: Windows DNS Fix
Open Command Prompt as Administrator:
ipconfig /flushdns
netsh winsock reset
(Then restart computer)

## Method 6: Alternative Browsers Test
- Try Firefox: https://www.mozilla.org/firefox/
- Try Opera: https://www.opera.com/
- These browsers might work better with Streamlit
