# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FREITAKT.webp

Name: fm1-FREITAKT
Version: 1.2.0
Release: 1.beta%{?dist}
Summary: Play the FM-1 like an Elektron box: scenes A/B with a crossfader, parameter slides that glide every machine's notes and knobs, machine locks and free polymeter/polyrhythm up to 1024 steps
License: GPL-3.0
URL: https://github.com/StripedBear/freitakt
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/freitakt-1.2.0-beta.fwsc

%description
Play the FM-1 like an Elektron box: scenes A/B with a crossfader, parameter slides that glide every machine's notes and knobs, machine locks and free polymeter/polyrhythm up to 1024 steps

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1.beta
- update to Wed Dec 30 2026-1