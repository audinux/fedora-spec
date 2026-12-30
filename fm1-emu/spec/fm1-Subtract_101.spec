# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Subtract_101.webp

Name: fm1-Subtract_101
Version: 0.1
Release: 1.beta7%{?dist}
Summary: A subtractive synth you can learn on: 15 short lessons and an ear trainer teach sound design on the FM-1 itself, and every knob explains what it does. 64 factory patches, 64 of your own, a rhythm generator, and a screen reader, large-print Zoom and high-contrast themes.
License: MPL-2.0
URL: https://github.com/BestChickCorea/subtract-101
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/subtract101-0.1-beta7.fwsc

%description
A subtractive synth you can learn on: 15 short lessons and an ear trainer teach sound design on the FM-1 itself, and every knob explains what it does. 64 factory patches, 64 of your own, a rhythm generator, and a screen reader, large-print Zoom and high-contrast themes.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1.beta7
- update to Wed Dec 30 2026-1