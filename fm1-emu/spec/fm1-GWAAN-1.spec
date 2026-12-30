# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GWAAN-1.webp

Name: fm1-GWAAN-1
Version: 0.4.3
Release: 1%{?dist}
Summary: A generative ambient drone synth that plays itself from power-on: a gliding FM voice, a deep sub drone with slowly changing chord fields, airy noise and distant beacon pings. Five scenes, feel-good knob macros, a live mixer, arpeggiator and freeze - never harsh.
License: MIT
URL: https://github.com/fedlic/fm1-gwaan1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/gwaan1-0.4.3.fwsc

%description
A generative ambient drone synth that plays itself from power-on: a gliding FM voice, a deep sub drone with slowly changing chord fields, airy noise and distant beacon pings. Five scenes, feel-good knob macros, a live mixer, arpeggiator and freeze - never harsh.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.3-1
- update to Wed Dec 30 2026-1