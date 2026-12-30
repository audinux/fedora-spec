# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Seamonster_Choir.webp

Name: fm1-Seamonster_Choir
Version: 2.8.0
Release: 1.beta%{?dist}
Summary: Play twenty sea monsters on a touch keyboard. Build a four-part choir, teach it a 32-step loop, or trade two calls and two replies. Dive an octave, add a cavern echo, or catch a two-second sound and play it backwards.
License: MPL-2.0
URL: https://github.com/cofab-apps/abyss-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/seamonsterchoir-2.8.0-beta.fwsc

%description
Play twenty sea monsters on a touch keyboard. Build a four-part choir, teach it a 32-step loop, or trade two calls and two replies. Dive an octave, add a cavern echo, or catch a two-second sound and play it backwards.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.8.0-1.beta
- update to Wed Dec 30 2026-1