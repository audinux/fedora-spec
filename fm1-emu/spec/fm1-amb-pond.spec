# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-amb-pond.webp

Name: fm1-amb-pond
Version: 0.1.2
Release: 1%{?dist}
Summary: A generative garden pond. Switch it on and it plays itself: breathing voices, water drops, a gliding bass and quiet drips, with echo and reverb. Nine pieces, from a quiet pond to rain and thunder. Pick a piece and a scale, take notes out or put them back, and let it grow.
License: MPL-2.0
URL: https://github.com/superxor/amb-pond
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ambpond-0.1.2.fwsc

%description
A generative garden pond. Switch it on and it plays itself: breathing voices, water drops, a gliding bass and quiet drips, with echo and reverb. Nine pieces, from a quiet pond to rain and thunder. Pick a piece and a scale, take notes out or put them back, and let it grow.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.2-1
- update to Wed Dec 30 2026-1