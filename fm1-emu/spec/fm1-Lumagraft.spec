# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Lumagraft.webp

Name: fm1-Lumagraft
Version: 1.0.1
Release: 1%{?dist}
Summary: A video synthesizer: no sound, only pictures. You build a picture live from a chain of small nodes, strongly influenced by hydra, and play it with the knobs, lists of steps, LFOs, trigger keys and effects. The picture goes to a computer as a USB camera.
License: GPL-3.0
URL: https://github.com/hacha/lumagraft
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lumagraft-1.0.1.fwsc

%description
A video synthesizer: no sound, only pictures. You build a picture live from a chain of small nodes, strongly influenced by hydra, and play it with the knobs, lists of steps, LFOs, trigger keys and effects. The picture goes to a computer as a USB camera.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Fri Jan 01 2027-1