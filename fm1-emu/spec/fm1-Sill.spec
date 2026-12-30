# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Sill.webp

Name: fm1-Sill
Version: 1.2.1
Release: 1.97c1112%{?dist}
Summary: Generative 90s eurodance, pickled in 1995. Press PLAY and Sill writes a song and plays it: offbeat basses, piano and supersaw stabs, a chorus hook with a choir and a key change for the last chorus. Ten styles; steer it with four knobs, break it down, push the key up and play the hook yourself.
License: GPL-3.0
URL: https://github.com/delirioux/sill
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sill-1.2.1-97c1112.fwsc

%description
Generative 90s eurodance, pickled in 1995. Press PLAY and Sill writes a song and plays it: offbeat basses, piano and supersaw stabs, a chorus hook with a choir and a key change for the last chorus. Ten styles; steer it with four knobs, break it down, push the key up and play the hook yourself.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.1-1.97c1112
- update to Wed Dec 30 2026-1