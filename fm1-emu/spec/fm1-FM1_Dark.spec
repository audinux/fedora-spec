# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1_Dark.webp

Name: fm1-FM1_Dark
Version: 0.16.1
Release: 1%{?dist}
Summary: A generative instrument for dark ambient: 74 evolving scenes of analog-style drones and melodies, with in-scale replies to your notes. Free, open-source hobby project. No affiliation. Made with ❤️ for the love of music.
License: GPL-3.0
URL: https://github.com/cindulasai/fm1-dark
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1dark-0.16.1.fwsc

%description
A generative instrument for dark ambient: 74 evolving scenes of analog-style drones and melodies, with in-scale replies to your notes. Free, open-source hobby project. No affiliation. Made with ❤️ for the love of music.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.16.1-1
- update to Wed Dec 30 2026-1