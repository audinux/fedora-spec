# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-Dark_Funk_Durcal_Synt.webp

Name: fm1-Dark_Funk_Durcal_Synt
Version: 1.8.2
Release: 1.dfd12%{?dist}
Summary: One press, a whole dark-funk track. Pick two of 15 styles and RITUAL summons all 4 tracks at once, always in key: acid, chopped breaks, jungle, warped funk. Play it live with mutes, stutter, build and drop; NEXT suggests your next phrase, DICE rolls everything, and an eye on screen burns with it.
License: GPL-3.0
URL: https://github.com/drophlex/dark-funk-durcal-synt-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/darkfunkdurcalsynt-1.8.2-dfd12.fwsc

%description
One press, a whole dark-funk track. Pick two of 15 styles and RITUAL summons all 4 tracks at once, always in key: acid, chopped breaks, jungle, warped funk. Play it live with mutes, stutter, build and drop; NEXT suggests your next phrase, DICE rolls everything, and an eye on screen burns with it.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.dfd12
- update to Thu Dec 17 2026-1