# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SYNWAV.webp

Name: fm1-SYNWAV
Version: 0.23
Release: 1%{?dist}
Summary: A multiplayer game for two or three FM-1s, or one against the computer. Waveforms, ADSR envelopes and FM algorithms become gameplay, with real-time audiovisual feedback. It installs from one FM-1 to another, no computer needed. An experiment in AI-assisted development, play and education.
License: GPL-3.0
URL: https://github.com/PSW5/synwav
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/synwav-0.23.fwsc

%description
A multiplayer game for two or three FM-1s, or one against the computer. Waveforms, ADSR envelopes and FM algorithms become gameplay, with real-time audiovisual feedback. It installs from one FM-1 to another, no computer needed. An experiment in AI-assisted development, play and education.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.23-1
- update to Wed Dec 30 2026-1