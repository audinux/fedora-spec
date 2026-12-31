# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Pocket_Pouch_FM.webp

Name: fm1-Pocket_Pouch_FM
Version: 0.3.1
Release: 1.beta%{?dist}
Summary: Independent Koala Sampler USB MIDI companion with 64 pads, eight-track sequencer, performance macros and original eight-voice synth. Experimental beta.
License: MPL-2.0
URL: https://github.com/SonicAirPollution/Pocket-Pouch-FM
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/pocketpouchfm-0.3.1-beta.fwsc

%description
Independent Koala Sampler USB MIDI companion with 64 pads, eight-track sequencer, performance macros and original eight-voice synth. Experimental beta.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.1-1.beta
- update to Thu Dec 31 2026-1