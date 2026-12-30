# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Lezvie.webp

Name: fm1-Lezvie
Version: 0.21
Release: 1%{?dist}
Summary: An acid groovebox for the FM-1 with eight TR-909 drum tracks, two monophonic bass parts, and up to 32 steps per pattern. Pick from three recordings per drum, shape the mix with sidechain and RAT distortion, and perform with live filter controls, fills, and rolls.
License: GPL-3.0
URL: https://github.com/MaxMaximoff/lezvie
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lezvie-0.21.fwsc

%description
An acid groovebox for the FM-1 with eight TR-909 drum tracks, two monophonic bass parts, and up to 32 steps per pattern. Pick from three recordings per drum, shape the mix with sidechain and RAT distortion, and perform with live filter controls, fills, and rolls.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.21-1
- update to Wed Dec 30 2026-1