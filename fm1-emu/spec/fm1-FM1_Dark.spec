# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-FM1_Dark.webp

Name: fm1-FM1_Dark
Version: 0.16.1
Release: 1%{?dist}
Summary: A generative music instrument for dark ambient. 74 original scenes with loud, clear analog-style drones and evolving melodies. ALGORITHM drifts through 32 voicings and 32 analog drone engines on its own, nearest sound to nearest. Play a note to invite an in-scale reply or shape eight drone layers.
License: GPL-3.0
URL: https://github.com/cindulasai/fm1-dark
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1dark-0.16.1.fwsc

%description
A generative music instrument for dark ambient. 74 original scenes with loud, clear analog-style drones and evolving melodies. ALGORITHM drifts through 32 voicings and 32 analog drone engines on its own, nearest sound to nearest. Play a note to invite an in-scale reply or shape eight drone layers.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Dec 19 2026 Yann Collette <ycollette.nospam@free.fr> - 0.16.1-1
- update to Sat Dec 19 2026-1