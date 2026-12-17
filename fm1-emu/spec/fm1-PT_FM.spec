# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-PT_FM.webp

Name: fm1-PT_FM
Version: 0.26
Release: 1%{?dist}
Summary: A tracker: patterns up to 16 tracks wide play DX7 FM, Juno-106, TB-303 and chip synths, samples and FUSION (a chord, layer or kit on each key), up to 16 voices. A loop station, two DJ decks, effects with punch-ins, automations, velocity keys, MIDI and clock in and out, USB audio.
License: GPL-3.0
URL: https://github.com/hitosu/ptfm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ptfm-0.26+91deae9e.fwsc

%description
A tracker: patterns up to 16 tracks wide play DX7 FM, Juno-106, TB-303 and chip synths, samples and FUSION (a chord, layer or kit on each key), up to 16 voices. A loop station, two DJ decks, effects with punch-ins, automations, velocity keys, MIDI and clock in and out, USB audio.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.26-1
- update to Thu Dec 17 2026-1