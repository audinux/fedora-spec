# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Dark_Funk_Durcal_Synt.webp

Name: fm1-Dark_Funk_Durcal_Synt
Version: 1.8.2
Release: 1.dfd12%{?dist}
Summary: Build a whole dark-funk track with one press. Pick two of 15 styles and RITUAL writes drums, acid, bass and melody together, always in key. Then play it live with mutes, stutter, build and drop, and let NEXT suggest your next phrase.
License: GPL-3.0
URL: https://github.com/drophlex/dark-funk-durcal-synt-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/darkfunkdurcalsynt-1.8.2-dfd12.fwsc

%description
Build a whole dark-funk track with one press. Pick two of 15 styles and RITUAL writes drums, acid, bass and melody together, always in key. Then play it live with mutes, stutter, build and drop, and let NEXT suggest your next phrase.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.dfd12
- update to Wed Dec 30 2026-1