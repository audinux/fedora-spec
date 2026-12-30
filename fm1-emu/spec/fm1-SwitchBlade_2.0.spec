# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SwitchBlade_2.0.webp

Name: fm1-SwitchBlade_2.0
Version: 2.0
Release: 1%{?dist}
Summary: A four-part groovebox: eight synth engines (OB-Z, WAVE, NANO, JUNO, JP-Z, CZ-Z, PRO-5, MICRO), any four at once, 400 presets, plus BEAT-Z drums on SEL. Step sequencer with locks and ratchets, 16 scenes with MORPH, 16 live effects on the keys. Saves on newer FM-1s. Built on Felucca.
License: GPL-3.0
URL: https://github.com/OllieNicklinUK/switchblade
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/switchblade20-2.0.fwsc

%description
A four-part groovebox: eight synth engines (OB-Z, WAVE, NANO, JUNO, JP-Z, CZ-Z, PRO-5, MICRO), any four at once, 400 presets, plus BEAT-Z drums on SEL. Step sequencer with locks and ratchets, 16 scenes with MORPH, 16 live effects on the keys. Saves on newer FM-1s. Built on Felucca.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0-1
- update to Wed Dec 30 2026-1