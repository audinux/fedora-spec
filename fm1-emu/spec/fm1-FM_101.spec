# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM_101.webp

Name: fm1-FM_101
Version: 0.8.2
Release: 1.beta%{?dist}
Summary: A three-operator FM synth that teaches you FM. Turn a knob: the screen shows the harmonics and says what just changed. 15 lessons and an Ear Trainer on the FM-1 itself, 48 factory sounds and 64 places for your own, a rhythm generator, large print, and live control from a web page.
License: MPL-2.0
URL: https://github.com/BestChickCorea/fm-101
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm101-0.8.2-beta.fwsc

%description
A three-operator FM synth that teaches you FM. Turn a knob: the screen shows the harmonics and says what just changed. 15 lessons and an Ear Trainer on the FM-1 itself, 48 factory sounds and 64 places for your own, a rhythm generator, large print, and live control from a web page.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.8.2-1.beta
- update to Wed Dec 30 2026-1