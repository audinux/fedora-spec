# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Wanderer.webp

Name: fm1-Wanderer
Version: 1.4.0
Release: 1%{?dist}
Summary: Wanderer 3.1 RC1: author-tested synth for low-vision musicians, designed with low vision in mind. Protect an Anchor, evolve a Layer, 150 sounds, Scatter and Pattern, six colour themes with a high-contrast option, Zoom and clear knob controls. The first start erases saved Wanderer projects and…
License: GPL-3.0
URL: https://github.com/spinnicholas/lvm-wanderer-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wanderer-1.4.0.fwsc

%description
Wanderer 3.1 RC1: author-tested synth for low-vision musicians, designed with low vision in mind. Protect an Anchor, evolve a Layer, 150 sounds, Scatter and Pattern, six colour themes with a high-contrast option, Zoom and clear knob controls. The first start erases saved Wanderer projects and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.0-1
- update to Wed Dec 30 2026-1