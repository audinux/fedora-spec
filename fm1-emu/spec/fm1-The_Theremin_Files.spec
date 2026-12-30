# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-The_Theremin_Files.webp

Name: fm1-The_Theremin_Files
Version: 0.07
Release: 1%{?dist}
Summary: A platform game: Clara sneaks into Area 51 to free Iwor and destroy the Hypertheremin. Played on the keys, with 4 or 12 levels, guards, robots, lasers and secret rooms. The music runs live on FM voices in eight styles, from Game and House to Jazz and Exotica.
License: MIT
URL: https://github.com/ascorbin/the-theremin-files-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/thethereminfiles-0.07.fwsc

%description
A platform game: Clara sneaks into Area 51 to free Iwor and destroy the Hypertheremin. Played on the keys, with 4 or 12 levels, guards, robots, lasers and secret rooms. The music runs live on FM voices in eight styles, from Game and House to Jazz and Exotica.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.07-1
- update to Wed Dec 30 2026-1