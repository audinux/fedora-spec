# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-orrery.webp

Name: fm1-orrery
Version: 1.0.1
Release: 1%{?dist}
Summary: One six-operator FM sound you can read at a glance: a button is a page, four knob values in blue, green, white and orange over one picture. Operators drawn as bodies circling each other, a four-track looper with a sound and effects per track, 256 places for sounds, DX7 import.
License: GPL-3.0
URL: https://github.com/itsmikato/orrery
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/orrery-1.0.1.fwsc

%description
One six-operator FM sound you can read at a glance: a button is a page, four knob values in blue, green, white and orange over one picture. Operators drawn as bodies circling each other, a four-track looper with a sound and effects per track, 256 places for sounds, DX7 import.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Thu Dec 17 2026-1