# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Wolf_Fifths.webp

Name: fm1-Wolf_Fifths
Version: 13
Release: 1%{?dist}
Summary: Learn music theory by playing it: every chord and scale, a lesson with a tune for each of 14 scales, the circle of fifths in major and minor, and quizzes on the keys and by ear that bring back what you miss. Hold any notes and it names them. Eleven synthesized sounds.
License: MPL-2.0
URL: https://github.com/andrewralon/wolf-fifths
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wolffifths-13.fwsc

%description
Learn music theory by playing it: every chord and scale, a lesson with a tune for each of 14 scales, the circle of fifths in major and minor, and quizzes on the keys and by ear that bring back what you miss. Hold any notes and it names them. Eleven synthesized sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 13-1
- update to Fri Jan 01 2027-1