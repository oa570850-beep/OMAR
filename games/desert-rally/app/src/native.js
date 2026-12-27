// إضافات الهاتف التي تستعملها اللعبة من خلال window.Native
import {Capacitor} from '@capacitor/core';
import {App} from '@capacitor/app';
import {Haptics} from '@capacitor/haptics';
import {Preferences} from '@capacitor/preferences';
import {StatusBar} from '@capacitor/status-bar';
if(Capacitor.isNativePlatform())window.Native={App,Haptics,Preferences,StatusBar};
