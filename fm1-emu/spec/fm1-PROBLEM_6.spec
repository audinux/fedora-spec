# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PROBLEM_6.webp

Name: fm1-PROBLEM_6
Version: 1.8.0
Release: 1%{?dist}
Summary: A 7-voice analogue-style polysynth in the spirit of the classic American analogue polys: two oscillators with continuously variable shape, hard sync and a sub-octave, a high-pass into a self-oscillating 4-pole low-pass, the classic POLY MOD, VINTAGE voice character (SELECT), VOICE SPREAD…
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/PROBLEM-6
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/prophet67-1.8.0.fwsc

%description
A 7-voice analogue-style polysynth in the spirit of the classic American analogue polys: two oscillators with continuously variable shape, hard sync and a sub-octave, a high-pass into a self-oscillating 4-pole low-pass, the classic POLY MOD, VINTAGE voice character (SELECT), VOICE SPREAD…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.0-1
- update to Wed Dec 30 2026-1