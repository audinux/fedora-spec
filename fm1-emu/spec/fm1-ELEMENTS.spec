# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-ELEMENTS.webp

Name: fm1-ELEMENTS
Version: 1.0.2
Release: 1%{?dist}
Summary: Jam wirelessly in DUO on two FM-1s. Stack dirty sub-bass dub wubs, ambient pads and lush piano chords across 8 recorded layers and 12 instruments, each with its own effects, then punch in effects across the whole track. Record it all over USB.
License: GPL-3.0
URL: https://github.com/benwager/fm1-elements
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/elements-1.0.2.fwsc

%description
Jam wirelessly in DUO on two FM-1s. Stack dirty sub-bass dub wubs, ambient pads and lush piano chords across 8 recorded layers and 12 instruments, each with its own effects, then punch in effects across the whole track. Record it all over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 21 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Mon Dec 21 2026-1