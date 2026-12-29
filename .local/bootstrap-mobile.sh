set -eu
root="$PWD"
export PATH="$PWD/.local/tools/sdk/flutter/bin:$PATH"
export ANDROID_HOME="$PWD/.local/tools/android"
export JAVA_HOME="$PWD/.local/tools/jdk"
export GRADLE_USER_HOME="$PWD/.local/gradle"
export FLUTTER_SUPPRESS_ANALYTICS=true
flutter create --no-pub --platforms=android --org edu.prok --project-name prok_mobile .local/android-template
cp -R .local/android-template/android mobile/
cd mobile
sed -i 's|<application|<uses-permission android:name="android.permission.INTERNET" />\n    <application|;s/android:label="prok_mobile"/android:label="PROK"/' android/app/src/main/AndroidManifest.xml
sed -i '/<\/manifest>/i\    <application android:usesCleartextTraffic="true" />' android/app/src/debug/AndroidManifest.xml
sed -i 's/gradle-9.5.0-all.zip/gradle-9.5.0-bin.zip/' android/gradle/wrapper/gradle-wrapper.properties
grep -q 'gradle-9.5.0-bin.zip' android/gradle/wrapper/gradle-wrapper.properties
echo "distributionSha256Sum=$(cat ../.local/tools/gradle.sha)" >> android/gradle/wrapper/gradle-wrapper.properties
sed -i 's/^org.gradle.jvmargs=.*/org.gradle.jvmargs=-Xmx3G -XX:MaxMetaspaceSize=768m -Dfile.encoding=UTF-8/' android/gradle.properties
echo 'org.gradle.workers.max=2' >>android/gradle.properties
flutter pub get
flutter analyze --no-pub >../.local/analyze.log 2>&1 || tail -8 ../.local/analyze.log
flutter test --no-pub >../.local/mobile-tests.log 2>&1 || tail -10 ../.local/mobile-tests.log
