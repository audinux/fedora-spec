# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ELEMENTS.webp

Name: fm1-ELEMENTS
Version: 1.0.4
Release: 1%{?dist}
Summary: A live looper with 12 instruments and 8 layers. Stack dirty sub-bass dub wubs, ambient pads and lush piano chords, lock sounds to steps and record punch-in effects. Play it from a sequencer over TRS or USB MIDI, record the mix over USB, or jam wirelessly in DUO on two FM-1s.
License: GPL-3.0
URL: https://github.com/benwager/fm1-elements
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/elements-1.0.4.fwsc

%description
A live looper with 12 instruments and 8 layers. Stack dirty sub-bass dub wubs, ambient pads and lush piano chords, lock sounds to steps and record punch-in effects. Play it from a sequencer over TRS or USB MIDI, record the mix over USB, or jam wirelessly in DUO on two FM-1s.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.4-1
- update to Thu Dec 31 2026-1