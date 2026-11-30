# Fedora counterpart of regolith-system-ubuntu (https://github.com/regolith-linux/regolith-system-ubuntu):
# the same metapackage with Fedora's package names. Ubuntu-only dependencies (gnome-system-tools,
# gsettings-ubuntu-schemas, Conflicts: indicator-application) have no Fedora counterpart and are left out.
%global debug_package %{nil}

Name:           regolith-system-fedora
Version:        1.1.0
Release:        1%{?dist}
Summary:        Metapackage that describes a system with Regolith
License:        GPL-3.0-or-later
URL:            https://github.com/regolith-linux-fedora/regolith-system-fedora
Source0:        %{name}-%{version}.tar.gz

Requires:       regolith-desktop
# Ubuntu: lightdm | x-display-manager, and Recommends: regolith-lightdm-config. On Fedora, gnome-flashback already
# requires GDM, which runs the Regolith session, so recommending LightDM would add a second display manager.
# Every Fedora display manager provides service(graphical-login); regolith-lightdm-config stays available.
Requires:       service(graphical-login)
Requires:       xorg-x11-xinit
Requires:       ibus
Requires:       NetworkManager-config-connectivity-fedora
Recommends:     plymouth-theme-regolith-logo
Recommends:     avahi-ui-gtk3

%description
This package installs a complete Regolith system on Fedora, for example for
image builds. On aarch64 it also makes Xorg use the Raspberry Pi's vc4 display
device.

%prep
%autosetup

%build

%install
# The vc4 display driver only exists on Raspberry Pi hardware
%ifarch aarch64
install -Dpm 644 usr/share/X11/xorg.conf.d/99-regolith-vc4.conf %{buildroot}%{_datadir}/X11/xorg.conf.d/99-regolith-vc4.conf
%endif

%files
%ifarch aarch64
%{_datadir}/X11/xorg.conf.d/99-regolith-vc4.conf
%endif

%changelog
* Mon Nov 30 2026 Joseph Moon <joemoonmeta@meta.com> - 1.1.0-1
- Initial package, mirroring regolith-system-ubuntu 1.1.0
