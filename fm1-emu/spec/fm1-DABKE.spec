# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-DABKE.webp

Name: fm1-DABKE
Version: 0.41
Release: 1.beta%{?dist}
Summary: An Arabic wedding keyboard. Maqam scales with quarter tones on any note, dabke and shaabi rhythms, mijwiz, zurna, oud and qanun voices, a drone, eight tracks with loops and steps. Lean on a key and the note bends. An Akai MIDImix works as its mixer.
License: MPL-2.0
URL: https://github.com/wissamsader/dabke
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dabke-0.41-beta.fwsc

%description
An Arabic wedding keyboard. Maqam scales with quarter tones on any note, dabke and shaabi rhythms, mijwiz, zurna, oud and qanun voices, a drone, eight tracks with loops and steps. Lean on a key and the note bends. An Akai MIDImix works as its mixer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.41-1.beta
- update to Thu Dec 17 2026-1