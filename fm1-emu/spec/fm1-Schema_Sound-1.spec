# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Schema_Sound-1.webp

Name: fm1-Schema_Sound-1
Version: 0.13.4
Release: 1%{?dist}
Summary: Turn your FM-1 into a modular synth. Connect blocks on screen as you play. Layer a bright FM bell over a deep bass note, then move the delay so only the bell echoes.
License: MIT
URL: https://github.com/domjancik/schema-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/schmasound1-0.13.4.fwsc

%description
Turn your FM-1 into a modular synth. Connect blocks on screen as you play. Layer a bright FM bell over a deep bass note, then move the delay so only the bell echoes.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.13.4-1
- update to Wed Dec 30 2026-1